"""Small OpenAI-compatible Chat Completions adapter with no framework dependency."""

from __future__ import annotations

import json
import os
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from http.client import IncompleteRead, RemoteDisconnected

from .core import LLM_KEYS

RETRYABLE_HTTP = {408, 429, 500, 502, 503, 504}


class ModelConnectionError(RuntimeError):
    """The model endpoint did not return a complete response after retries."""


class ModelRouteUnavailable(ModelConnectionError):
    """An endpoint that previously answered returned HTTP 404 during the run."""


def _messages_summary_response(result: dict) -> tuple[dict, dict]:
    blocks = result.get("content")
    if result.get("role") != "assistant" or not isinstance(blocks, list):
        raise ModelConnectionError("网关的 Messages 恢复请求未返回助手消息。")
    text = "\n".join(block["text"] for block in blocks if block.get("type") == "text")
    calls = [
        {"id": block["id"], "type": "function", "function": {
            "name": block["name"], "arguments": json.dumps(block["input"], ensure_ascii=False),
        }}
        for block in blocks if block.get("type") == "tool_use"
    ]
    native_usage = result.get("usage") or {}
    usage = {}
    if "input_tokens" in native_usage and "output_tokens" in native_usage:
        prompt = sum(int(native_usage.get(key) or 0) for key in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        completion = int(native_usage["output_tokens"])
        usage = {"prompt_tokens": prompt, "completion_tokens": completion, "total_tokens": prompt + completion}
    return {"role": "assistant", "content": text or None, "tool_calls": calls}, usage


class ChatClient:
    def __init__(self, settings: dict, *, environment=None, emit=None, native_messages=False):
        if set(settings) - LLM_KEYS:
            raise ValueError("Unknown LLM settings. Credentials must come from environment variables.")
        env = os.environ if environment is None else environment
        self.base_url = env.get(settings.get("base_url_env", "AGENT1_BASE_URL"), "").rstrip("/")
        self.api_key = env.get(settings.get("api_key_env", "AGENT1_API_KEY"), "")
        self.model = env.get(settings.get("model_env", "AGENT1_MODEL"), "")
        if not all((self.base_url, self.api_key, self.model)):
            raise ValueError("LLM mode requires AGENT1_BASE_URL, AGENT1_API_KEY and AGENT1_MODEL (or configured environment variable names)")
        parsed = urllib.parse.urlparse(self.base_url)
        if parsed.scheme != "https" and not (parsed.scheme == "http" and parsed.hostname in {"localhost", "127.0.0.1", "::1"}):
            raise ValueError("Use an HTTPS model endpoint; HTTP is allowed only for localhost testing")
        if not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise ValueError("base_url must not contain credentials, a query or a fragment")
        self.settings = settings
        self.total_tokens = 0
        self.emit = emit
        self._route_verified = False
        self.native_messages = native_messages

    def complete(self, messages: list[dict], tools: list[dict], *, tool_choice="auto", recover_summary=False) -> dict:
        native_summary = recover_summary and self.native_messages
        headers = {"Content-Type": "application/json"}
        if native_summary:
            # The recovery request contains a fresh system prompt and one user message.
            system, user = messages
            tool = tools[0]["function"]
            body = {"model": self.model, "system": system["content"], "messages": [user],
                    "tools": [{"name": tool["name"], "description": tool["description"], "input_schema": tool["parameters"]}],
                    "tool_choice": {"type": "tool", "name": tool["name"]}}
            path = "/messages"
            headers.update({"Anthropic-Version": "2023-06-01", "Accept": "application/json"})
        else:
            body = {"model": self.model, "messages": messages, "tools": tools, "tool_choice": tool_choice}
            path = "/chat/completions"
        if self.settings.get("temperature") is not None:
            body["temperature"] = self.settings["temperature"]
        header = self.settings.get("auth_header", "Authorization")
        if header not in {"Authorization", "api-key"}:
            raise ValueError("auth_header must be Authorization or api-key")
        if self.settings.get("user_agent"):
            headers["User-Agent"] = self.settings["user_agent"]
        request = urllib.request.Request(self.base_url + path, data=json.dumps(body, ensure_ascii=False).encode("utf-8"), headers=headers, method="POST")
        request.add_unredirected_header(header.capitalize(), "Bearer " + self.api_key if header == "Authorization" else self.api_key)
        retries = max(int(self.settings.get("max_retries", 2)), 0)
        wait = self.settings.get("retry_wait_seconds")
        route_unavailable = False
        for attempt in range(retries + 1):
            try:
                with urllib.request.urlopen(request, timeout=self.settings.get("timeout_seconds", 60)) as response:
                    result = json.loads(response.read().decode("utf-8"))
                if native_summary:
                    message, usage = _messages_summary_response(result)
                else:
                    if not result.get("choices") or "message" not in result["choices"][0]:
                        raise RuntimeError("Endpoint returned no assistant message")
                    message, usage = result["choices"][0]["message"], result.get("usage") or {}
                    self._route_verified = True
                self.total_tokens += int(usage.get("total_tokens") or 0)
                return {"message": message, "usage": usage, "usage_reported": "total_tokens" in usage}
            except urllib.error.HTTPError as error:
                # Do not surface response bodies or headers that could echo credentials.
                status = error.code
                error.close()
                reason = f"HTTP {status}"
                if native_summary and status not in RETRYABLE_HTTP:
                    raise ModelConnectionError(f"网关拒绝 Messages 恢复请求（HTTP {status}）。") from None
                if status == 404:
                    if not self._route_verified:
                        raise RuntimeError("模型网关在首次成功响应前返回 HTTP 404。请核对 Chat Completions 路径和模型 ID。") from None
                    route_unavailable = True
                    reason = "已连通的模型网关在运行中返回 HTTP 404"
                elif status not in RETRYABLE_HTTP:
                    raise RuntimeError(f"Model endpoint {reason}; verify endpoint, model, tool support, authentication and quota") from None
            except (urllib.error.URLError, ConnectionError, TimeoutError, IncompleteRead, ssl.SSLEOFError) as error:
                cause = error.reason if isinstance(error, urllib.error.URLError) else error
                if isinstance(cause, ssl.SSLCertVerificationError):
                    raise RuntimeError("模型网关的 TLS 证书验证失败。") from None
                if isinstance(cause, (RemoteDisconnected, IncompleteRead, ssl.SSLEOFError)):
                    reason = "网关在完整响应返回前关闭连接"
                elif isinstance(cause, TimeoutError):
                    reason = "模型请求超时"
                else:
                    reason = "模型网关连接失败"
            except (AttributeError, KeyError, TypeError, ValueError):
                if native_summary:
                    raise ModelConnectionError("网关的 Messages 恢复请求返回了无效响应。") from None
                raise
            if attempt < retries:
                delay = wait if wait is not None else 2 ** min(attempt, 2)
                if self.emit:
                    self.emit("model_retry", reason=reason, retry=attempt + 1, max_retries=retries, delay_seconds=delay)
                time.sleep(delay)
        failure = ModelRouteUnavailable if route_unavailable else ModelConnectionError
        raise failure(f"模型请求在 {retries + 1} 次尝试后仍失败。最后错误：{reason}。")
