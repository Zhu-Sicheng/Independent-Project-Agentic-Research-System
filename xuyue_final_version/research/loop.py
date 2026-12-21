"""A bounded tool-calling loop shared by both specialist roles."""

from __future__ import annotations

import json
from dataclasses import dataclass

from agent1.core import clean_json

EXHAUSTED_BUDGETS = {
    "tool_budget_exhausted": ("工具调用", "completed_at_tool_budget"),
    "turn_budget_exhausted": ("模型轮次", "completed_at_turn_budget"),
}


@dataclass
class ModelBudget:
    """One allowance per specialist, shared across pipeline rounds and batches."""
    turns: int
    tool_calls: int

    def closing_reason(self, stage):
        for label, remaining in (("模型对话", self.turns), ("工具调用", self.tool_calls)):
            if remaining <= 1:
                detail = "已用完" if remaining == 0 else "仅剩最后一次"
                return f"Agent {stage} 的{label}额度{detail}，结束迭代并汇总回测。"
        return None


def tool(name: str, description: str, properties: dict, strict: bool = False) -> dict:
    function = {"name": name, "description": description, "parameters": {"type": "object", "properties": properties,
                "required": list(properties), "additionalProperties": False}}
    if strict:
        function["strict"] = True
    return {"type": "function", "function": function}


def _request_context(base, tools, exchanges, target_bytes):
    def size(value):
        return len(json.dumps(value, ensure_ascii=False).encode("utf-8"))

    remaining = target_bytes - size({"messages": base, "tools": tools})
    retained = []
    for exchange in reversed(exchanges):
        exchange_bytes = size(exchange)
        # Always carry the tool results that answer the most recent assistant message.
        if retained and exchange_bytes > remaining:
            break
        retained.append(exchange)
        remaining -= exchange_bytes
    messages = base + [message for exchange in reversed(retained) for message in exchange]
    return messages, len(retained), size({"messages": messages, "tools": tools})


def run_loop(agent, client, prompt: str, context: dict, tools: list[dict], *, context_target_bytes=None, progress=None) -> str:
    artifacts = agent.artifacts
    separators = (",", ":") if context_target_bytes is not None else None

    def encode(value):
        return json.dumps(clean_json(value), ensure_ascii=False, allow_nan=False, separators=separators)

    exchanges = []
    calls_used, usage = 0, []
    budget = getattr(agent, "budget", None) or ModelBudget(agent.config.max_turns, agent.config.max_tool_calls)
    for turn in range(budget.turns):
        if budget.tool_calls <= 0:
            return "tool_budget_exhausted"
        remaining = {"turns": budget.turns, "tool_calls": budget.tool_calls}
        current = {**context, "remaining_budget": remaining}
        if progress is not None and exchanges:
            current["progress"] = progress()
        base = [{"role": "system", "content": prompt}, {"role": "user", "content": encode(current)}]
        if turn == 0:
            artifacts.log("model_initial_context", messages=base, tools=tools)
        if context_target_bytes is None:
            messages = base + [message for exchange in exchanges for message in exchange]
        else:
            messages, kept, request_bytes = _request_context(base, tools, exchanges, context_target_bytes)
            artifacts.log("model_request", turn=turn + 1, context_bytes=request_bytes,
                          retained_turns=kept, omitted_turns=len(exchanges) - kept, remaining_budget=remaining)
        budget.turns -= 1
        response = client.complete(messages, tools)
        raw = response["message"]
        calls = raw.get("tool_calls") or []
        message = {"role": "assistant", "content": raw.get("content")}
        if calls:
            message["tool_calls"] = calls
        exchange = [message]
        exchanges.append(exchange)
        usage.append(response.get("usage", {}))
        artifacts.log("model_response", turn=turn + 1, message=message, usage=response.get("usage", {}))
        if not calls:
            exchange.append({"role": "user", "content": "请用工具提交经过检查的结果，或明确记录不能完成的原因。自由文本不作为完成状态。"})
            continue
        seen = set()
        for call in calls:
            if agent.finished or budget.tool_calls <= 0:
                break
            identity = call.get("id")
            if not isinstance(identity, str) or not identity or identity in seen or call.get("type") != "function":
                raise ValueError("Invalid provider tool-call identity/type")
            seen.add(identity)
            name = call.get("function", {}).get("name", "")
            try:
                budget.tool_calls -= 1
                calls_used += 1
                arguments = call.get("function", {}).get("arguments", "")
                if not isinstance(arguments, str) or len(arguments) > 40000:
                    raise ValueError("Tool arguments must be bounded JSON text")
                arguments = json.loads(arguments)
                if not isinstance(arguments, dict):
                    raise ValueError("Tool arguments must be an object")
                observation = {"ok": True, "result": agent.dispatch(name, arguments)}
            except Exception as error:
                observation = {"ok": False, "error": f"{type(error).__name__}: {error}"}
            artifacts.log("tool_result", name=name, call_id=identity, result=observation)
            exchange.append({"role": "tool", "tool_call_id": identity, "content": encode(observation)})
        artifacts.state("running", tool_calls=calls_used, llm_usage=usage)
        if agent.finished:
            return "completed"
    return "tool_budget_exhausted" if budget.tool_calls <= 0 else "turn_budget_exhausted"
