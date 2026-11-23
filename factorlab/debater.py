"""Debater agent -- a pre-evaluation red team for Agent-3 expressions.

The debater sees the economic hypothesis (mechanism, signal concept, expected
direction, horizon) and the translated expression, and challenges it on
**economic meaning and practical logic**, not on performance: does the
expression actually measure the story, are the fields used for what they mean,
do the windows match the claimed decay, is the trade implementable, or is the
expression a trivial proxy / tautology?

It returns a structured verdict (``sound`` / ``concerns`` / ``reject``) that is
stored on the evaluation record, handed to the reviewer as extra evidence and
written into the next feedback round. It never sees out-of-sample data.

The agent uses an LLM when one is configured and falls back to deterministic
structural checks otherwise (missing mechanism fields, time-scale mismatch,
single-field expressions). It is enabled by default in the merged pipeline and
can be switched off with ``--no-debate``.
"""

from __future__ import annotations

import json
import re
from typing import Any, Optional

VERDICTS = ("sound", "concerns", "reject")

_PANEL_FIELDS = {
    "open",
    "high",
    "low",
    "close",
    "volume",
    "returns",
    "log_returns",
    "amount",
    "adv20",
    "cap",
    "cap_rank",
    "range",
    "close_position",
    "intraday_return",
    "overnight_return",
}

_OPERATOR_NAMES = {
    # a small guard: anything that looks like an operator name is not a field
    "abs",
    "sign",
    "log",
    "log1p",
    "sqrt",
    "exp",
    "signed_power",
    "clip",
    "nan_to_num",
    "max",
    "min",
    "if_else",
    "safe_div",
    "rank",
    "zscore",
    "scale",
}


def debater_system() -> str:
    return """You are the DEBATER: an adversarial but constructive red-team reviewer of quantitative factor expressions.

You receive an economic hypothesis (mechanism, signal concept, expected direction, forecast horizon) and the implementation expression written by an implementation agent. Your job is to challenge the expression on **economic meaning and practical logic**. You are NOT judging performance and you do not receive performance numbers.

Challenge, in this order:

1. Construct validity -- does the expression actually measure the signal concept the hypothesis claims? Is the sign/orientation consistent with the stated mechanism? Do the lookback windows match the claimed decay horizon?
2. Field semantics -- is each field used for what it means (for example volume/amount measures activity and liquidity, not order-flow direction; close_position measures behaviour/positioning; price levels are non-stationary; derived fields must not silently duplicate each other)? Is a field used where its coverage is known to be weak?
3. Real-world logic -- who is on the other side of the trade, what friction stops arbitrage, does the effect survive actual trading (shorting constraints, crowding, turnover, market impact, universe/listing biases), and does the story apply to the stated universe and regime?
4. Tautology and proxies -- does the expression mechanically contain forward-looking information, or is it a trivial proxy for size, liquidity or a well-known style factor rather than the stated mechanism?
5. Hypothesis alignment -- does the expression test the hypothesis, or something different from what the mechanism describes?

Be specific and practical: name the field, window or construction that is questionable. Ask at most 3 sharp questions the implementation agent could answer by reconstructing the factor. Do not discuss historical performance statistics, do not ask for more data segments, and never mention out-of-sample numbers.

Return exactly this JSON object:
{
  "verdict": "sound | concerns | reject",
  "hypothesis_alignment": "does the expression test the stated mechanism? 1-3 sentences",
  "economic_objection": "the main economic meaning objection, or empty string if none",
  "logic_objection": "the main practical-logic objection, or empty string if none",
  "questions": ["at most three concrete questions"],
  "severity": 0.0,
  "suggested_fix": "one concrete construction change, or null"
}

Use "reject" only when the expression cannot possibly measure the hypothesised mechanism (wrong field role, wrong sign logic, or a tautology). Use "concerns" when the mechanism may be intact but the construction has a clear practical flaw. Use "sound" when no economic or practical objection remains."""


def debater_user(hypothesis: dict, idea: dict, expression: str) -> str:
    payload = {
        "hypothesis": {
            "name": hypothesis.get("name"),
            "family": hypothesis.get("family"),
            "mechanism": hypothesis.get("mechanism"),
            "signal_concept": hypothesis.get("signal_concept"),
            "expected_sign": hypothesis.get("expected_sign"),
            "forecast_horizon_days": hypothesis.get("forecast_horizon_days"),
        },
        "idea": {
            "dataset_id": idea.get("dataset_id"),
            "required_fields": idea.get("required_fields"),
            "lookback_hint_days": idea.get("lookback_hint_days"),
            "applicability": idea.get("applicability"),
            "failure_modes": idea.get("failure_modes"),
        },
        "implementation": {"kind": "expression", "expression": expression},
    }
    return (
        "Review the implementation against the hypothesis. Evidence:\n```json\n"
        + json.dumps(payload, ensure_ascii=False, indent=2)
        + "\n```\n\nReturn exactly the JSON schema from your instructions."
    )


def _expression_fields(expression: str) -> set[str]:
    # drop string literals (driver names) and operator calls, then everything
    # left is a data field reference
    text = re.sub(r'"[^"]*"|\'[^\']*\'', " ", expression)
    text = re.sub(r"[A-Za-z_][A-Za-z0-9_]*\s*\(", " ", text)
    tokens = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", text))
    return {
        token
        for token in tokens
        if token not in _OPERATOR_NAMES and not token.startswith("field_")
    }


def _collect_windows(expression: str) -> list[int]:
    try:
        from factorlab.expr import parser as P

        return [int(window) for window in P.collect_windows(P.parse(expression))]
    except Exception:  # pragma: no cover - defensive
        return []


def _offline_debate(hypothesis: dict, idea: dict, expression: str) -> dict:
    """Deterministic structural checks used when no LLM is configured."""
    required = {str(name) for name in (idea.get("required_fields") or [])}
    fields = _expression_fields(expression)
    windows = _collect_windows(expression)
    horizon = hypothesis.get("forecast_horizon_days") or idea.get("forecast_horizon_days")
    questions: list[str] = []
    economic: list[str] = []
    logic: list[str] = []
    severity = 0.0
    verdict = "sound"

    missing = sorted(required - fields) if required else []
    if missing:
        verdict = "reject"
        severity = max(severity, 0.8)
        economic.append(
            f"the expression does not use the mechanism fields {missing}; it cannot measure the stated concept"
        )
        questions.append(f"how does the expression measure the mechanism without {missing}?")

    unknown = sorted(field for field in fields if field not in _PANEL_FIELDS)
    if unknown:
        verdict = "concerns" if verdict != "reject" else verdict
        severity = max(severity, 0.45)
        logic.append(f"fields outside the pinned panel vocabulary are used: {unknown}")
        questions.append(f"what do the fields {unknown} mean in this dataset?")

    if windows and isinstance(horizon, (int, float)) and horizon > 0:
        longest = max(windows)
        ratio = longest / float(horizon)
        if ratio > 60:
            verdict = "reject"
            severity = max(severity, 0.75)
            logic.append(
                f"the longest lookback ({longest}d) is {ratio:.0f}x the claimed horizon ({horizon}d): "
                "the construction cannot measure the stated decay"
            )
        elif ratio > 10:
            if verdict == "sound":
                verdict = "concerns"
            severity = max(severity, 0.4)
            logic.append(
                f"the longest lookback ({longest}d) is much longer than the claimed horizon ({horizon}d)"
            )
            questions.append(f"why should a {longest}-day statistic predict a {int(horizon)}-day move?")

    stripped = expression.strip()
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", stripped):
        if verdict == "sound":
            verdict = "concerns"
        severity = max(severity, 0.35)
        economic.append("the expression is the raw field without any economic transform")
        questions.append("what transformation turns this field into the hypothesised signal?")

    if not economic and not logic:
        economic.append(
            "rules-only review found no structural objection; verify that the expression is not a "
            "proxy for a known style factor"
        )

    return {
        "verdict": verdict,
        "hypothesis_alignment": (
            "rules-only review: the expression uses "
            f"{sorted(fields & required) if required else sorted(fields)} from the required fields"
        ),
        "economic_objection": "; ".join(economic),
        "logic_objection": "; ".join(logic),
        "questions": questions[:3],
        "severity": round(min(severity, 1.0), 2),
        "suggested_fix": None,
        "source": "offline-rules",
    }


class DebaterAgent:
    """Pre-evaluation red team for expressions (LLM when available, rules otherwise)."""

    def __init__(self, llm, enabled: bool = True):
        self.llm = llm
        self.enabled = enabled
        self.last_source: Optional[str] = None

    @property
    def mode(self) -> str:
        return "llm" if getattr(self.llm, "available", False) else "offline-rules"

    def debate(self, hypothesis: dict, idea: dict, expression: str) -> dict:
        if not self.enabled:
            return {"verdict": "unknown", "source": "disabled"}
        if getattr(self.llm, "available", False):
            try:
                raw = self.llm.complete_json(
                    debater_system(), debater_user(hypothesis, idea, expression)
                )
                normalised = self._normalise(raw, hypothesis, idea, expression)
                if normalised is not None:
                    return normalised
            except Exception:  # pragma: no cover - defensive: LLM errors fall back
                pass
        return _offline_debate(hypothesis, idea, expression)

    # ------------------------------------------------------------------ #
    def _normalise(self, raw: Any, hypothesis: dict, idea: dict, expression: str) -> Optional[dict]:
        if not isinstance(raw, dict):
            return None
        verdict = str(raw.get("verdict", "")).lower().strip()
        if verdict not in VERDICTS:
            return None
        try:
            severity = float(raw.get("severity", 0.0))
        except (TypeError, ValueError):
            severity = 0.0
        questions = raw.get("questions") or []
        if not isinstance(questions, list):
            questions = [str(questions)]
        questions = [str(question) for question in questions if str(question).strip()][:3]
        suggested = raw.get("suggested_fix")
        suggested = None if suggested is None else str(suggested)[:600]
        return {
            "verdict": verdict,
            "hypothesis_alignment": str(raw.get("hypothesis_alignment", ""))[:1200],
            "economic_objection": str(raw.get("economic_objection", ""))[:1200],
            "logic_objection": str(raw.get("logic_objection", ""))[:1200],
            "questions": questions,
            "severity": round(max(0.0, min(1.0, severity)), 2),
            "suggested_fix": suggested,
            "source": "llm",
        }
