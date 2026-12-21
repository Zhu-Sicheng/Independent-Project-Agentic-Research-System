"""Persist the progress and visible outputs of one local research run."""

import json
import re
import uuid
from datetime import datetime, timezone
from threading import Lock

from agent1.core import clean_json, dump_json
from research.common import now_utc

VISIBLE_EVENTS = {
    "analysis_started", "analysis_completed", "analysis_failed", "model_request", "model_response", "model_retry", "model_summary_recovery", "tool_result",
    "idea_accepted", "idea_budget_finalized", "expression_accepted", "expression_rejected", "expression_budget_finalized",
    "expression_batch_started",
    "idea_deferred", "research_brief_received",
}


def public_message(message):
    content = message.get("content")
    if isinstance(content, str):
        content = re.sub(r"<(?:think|reasoning)>.*?(?:</(?:think|reasoning)>|$)", "", content, flags=re.I | re.S).strip()
    calls = []
    for item in message.get("tool_calls") or []:
        fn = item.get("function") or {}
        arguments = fn.get("arguments")
        if isinstance(arguments, str):
            try:
                arguments = json.loads(arguments)
            except ValueError:
                arguments = arguments[:500]
        calls.append({"tool": fn.get("name"), "arguments": arguments})
    return {"content": content if isinstance(content, str) else None, "tool_calls": calls}


class LiveRun:
    def __init__(self, root, options):
        self.id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8]
        self.root = root / self.id
        self.root.mkdir(parents=True, exist_ok=False)
        self.secrets = ()
        self._state_lock = Lock()
        self.state = {"run_id": self.id, "options": clean_json(options), "status": "queued",
                      "stage": None, "round": 0, "rounds": [], "agent1": None,
                      "started_at": now_utc(), "updated_at": now_utc(), "error": None}
        self.save()

    def redact(self, value):
        if isinstance(value, str):
            for secret in self.secrets:
                value = value.replace(secret, "[credential]")
        elif isinstance(value, list):
            value = [self.redact(item) for item in value]
        elif isinstance(value, dict):
            value = {key: self.redact(item) for key, item in value.items()}
        return value

    def save(self, **changes):
        with self._state_lock:
            self.state.update(changes, updated_at=now_utc())
            dump_json(self.root / "run_state.json", self.redact(self.state))

    def snapshot(self):
        with self._state_lock:
            return self.redact(clean_json(self.state))

    def event(self, stage, event, **payload):
        record = self.redact(clean_json({"time": now_utc(), "agent": stage, "round": self.state["round"],
                                        "event": event, "payload": payload}))
        with (self.root / "events.jsonl").open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(record, ensure_ascii=False, allow_nan=False) + "\n")

    def emitter(self, stage):
        def emit(event, **payload):
            if event not in VISIBLE_EVENTS:
                return
            if event == "model_response":
                payload["message"] = public_message(payload["message"])
            if event == "tool_result":
                result = payload["result"]
                if len(json.dumps(clean_json(result), ensure_ascii=False)) > 12000:
                    payload["result"] = {"preview": json.dumps(clean_json(result), ensure_ascii=False)[:10000], "truncated": True}
            self.event(stage, event, **payload)
        return emit

    def start_stage(self, stage, title):
        self.save(stage=stage)
        self.event(stage, "stage_started", title=title)

    def finish(self, status, reason):
        self.event(self.state["stage"], "run_finished", status=status, reason=reason)
        self.save(status=status, stop_reason=reason)


def read_events(path, cursor=0, limit=100):
    if not path.is_file():
        return {"events": [], "cursor": 0, "more": False}
    events = []
    with path.open("rb") as handle:
        handle.seek(min(cursor, path.stat().st_size))
        while len(events) < limit:
            position = handle.tell()
            line = handle.readline()
            if not line.endswith(b"\n"):
                handle.seek(position)
                break
            events.append(json.loads(line))
        cursor = handle.tell()
    return {"events": events, "cursor": cursor, "more": len(events) == limit}
