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

import csv
import json
import re
from pathlib import Path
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


def _card_excerpt(path: Path, max_rows: int = 4) -> dict:
    """Compact EDA + backtest evidence from one evolving field card."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return {}
    evidence: dict[str, Any] = {}
    sections = re.split(r"^## ", text, flags=re.M)
    for section in sections:
        title, _, body = section.partition("\n")
        title = title.strip()
        if title.startswith("EDA evidence"):
            rows = [line for line in body.splitlines() if line.startswith("|")]
            if len(rows) >= 3:
                evidence["eda"] = rows[: max_rows + 2]
        elif title.startswith("Backtest evidence"):
            rows = [line for line in body.splitlines() if line.startswith("|")]
            if len(rows) >= 3:
                evidence["backtests"] = rows[: max_rows + 2]
        elif title.startswith("Field card"):
            evidence["header"] = [line.strip("- ").strip() for line in body.splitlines() if line.strip()][:4]
    return evidence


def build_debate_evidence(
    expression: str,
    field_cards_dir: Optional[Path] = None,
    prior_records: Optional[list[dict]] = None,
    max_chars: int = 2600,
) -> dict:
    """Extra information the debater gets but the expression agent does not.

    The expression agent only gets the idea text, the operator registry and its
    research memory. The debater (when evidence is enabled) additionally sees
    the EDA evidence attached to every field in the expression (semantic role,
    coverage, point-in-time caveats from Agent 1) plus the backtests already
    run on those fields, and a compact history of this run's earlier
    evaluations. This lets it challenge field misuse and duplication with facts
    instead of only with the hypothesis text.
    """
    evidence: dict[str, Any] = {}
    fields = sorted(_expression_fields(expression))
    if field_cards_dir is not None and fields:
        cards_dir = Path(field_cards_dir)
        cards = {}
        for field in fields:
            card = cards_dir / f"{field}.md"
            if card.exists():
                excerpt = _card_excerpt(card)
                if excerpt:
                    cards[field] = excerpt
        if cards:
            evidence["field_cards"] = cards
    if prior_records:
        history = []
        for record in prior_records[-8:]:
            expression_text = str(record.get("expression") or "")[:70]
            metrics = ((record.get("is") or {}).get("metrics")) or {}
            debate = record.get("debate") or {}
            history.append(
                {
                    "expression": expression_text,
                    "decision": record.get("decision"),
                    "debate_verdict": debate.get("verdict"),
                    "is_sharpe": metrics.get("sharpe"),
                }
            )
        evidence["earlier_evaluations_in_this_run"] = history
    # keep the prompt bounded
    text = json.dumps(evidence, ensure_ascii=False)
    if len(text) > max_chars:
        evidence = {
            "field_cards": {
                field: {"eda": rows[:2], "backtests": rows[2:4]}
                for field, card in (evidence.get("field_cards") or {}).items()
                for rows in [card.get("eda", [])[:2] + card.get("backtests", [])[:2]]
            },
            "earlier_evaluations_in_this_run": (evidence.get("earlier_evaluations_in_this_run") or [])[-4:],
        }
    return evidence


def _operator_excerpt(operator_doc: str, expression: str, max_lines: int = 8) -> str:
    tokens = set(re.findall(r"([A-Za-z_][A-Za-z0-9_]*)\s*\(", expression))
    if not tokens or not operator_doc:
        return ""
    lines = []
    for line in operator_doc.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if any(token in stripped for token in tokens):
            lines.append(stripped[:180])
            if len(lines) >= max_lines:
                break
    return "\n".join(lines)


def _taxonomy_excerpt(taxonomy_doc: str, max_lines: int = 24) -> str:
    lines = []
    for line in (taxonomy_doc or "").splitlines():
        stripped = line.strip()
        if stripped.startswith("## ") or stripped.startswith("### "):
            lines.append(stripped.lstrip("# ").strip()[:120])
            if len(lines) >= max_lines:
                break
    return "\n".join(lines)


def load_field_catalog(agent1_dir: Optional[Path]) -> dict:
    """Panel field -> raw data-catalog rows from the Agent-1 run that fed this unit."""
    if not agent1_dir:
        return {}
    path = Path(agent1_dir) / "field_catalog.csv"
    if not path.exists():
        return {}
    try:
        from factorlab.field_cards import _catalog_to_panel
    except Exception:  # pragma: no cover
        return {}
    catalog: dict = {}
    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                field = _catalog_to_panel(str(row.get("name") or ""))
                if field is None:
                    continue
                catalog.setdefault(field, []).append(
                    {
                        "source_field": row.get("name"),
                        "dataset_id": row.get("dataset_id"),
                        "semantic_role": row.get("semantic_role"),
                        "factor_usage": row.get("factor_usage"),
                        "unit": row.get("unit"),
                        "missing_fraction": row.get("missing_fraction"),
                        "blocking_reasons": str(row.get("blocking_reasons") or "")[:160],
                    }
                )
    except (OSError, csv.Error):
        return {}
    return catalog


def load_global_history(limit: int = 30) -> list:
    """Recent evaluated factors across the experiment store (cross-campaign memory)."""
    try:
        from factorlab.experiments_store import iter_evaluation_files
    except Exception:  # pragma: no cover
        return []
    try:
        files = sorted(iter_evaluation_files(), key=lambda path: path.stat().st_mtime, reverse=True)
    except OSError:
        return []
    history: list = []
    seen = set()
    for path in files[:25]:
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for record in payload.get("records") or []:
            if record.get("status") != "evaluated" or not record.get("expression"):
                continue
            expression = str(record.get("expression"))
            if expression in seen:
                continue
            seen.add(expression)
            metrics = ((record.get("is") or {}).get("metrics")) or {}
            history.append(
                {
                    "expression": expression[:70],
                    "decision": record.get("decision"),
                    "is_sharpe": metrics.get("sharpe"),
                    "family": record.get("_family"),
                    "debate_verdict": (record.get("debate") or {}).get("verdict"),
                }
            )
            if len(history) >= limit:
                return history
    return history


def build_rich_evidence(
    expression: str,
    field_cards_dir: Optional[Path] = None,
    prior_records: Optional[list] = None,
    idea_batch: Optional[dict] = None,
    catalog: Optional[dict] = None,
    global_history: Optional[list] = None,
    operator_doc: str = "",
    taxonomy_doc: str = "",
    max_chars: int = 16000,
) -> dict:
    """Informed+ evidence: field cards, data catalog, idea batch, global history,
    operator semantics and the anomaly taxonomy."""
    evidence = build_debate_evidence(expression, field_cards_dir, prior_records)
    fields = sorted(_expression_fields(expression))
    if catalog:
        rows = []
        for field in fields:
            for row in (catalog.get(field) or [])[:2]:
                rows.append({"field": field, **row})
        if rows:
            evidence["data_catalog"] = rows[:4]
    if idea_batch:
        ideas = []
        for idea in list(idea_batch.values())[:8]:
            ideas.append(
                {
                    "title": str(idea.get("title") or "")[:90],
                    "family": idea.get("family"),
                    "mechanism": str(idea.get("mechanism") or "")[:140],
                    "required_fields": idea.get("required_fields"),
                }
            )
        if ideas:
            evidence["idea_batch"] = ideas
    if global_history:
        evidence["global_history"] = global_history[:16]
    excerpt = _operator_excerpt(operator_doc, expression)
    if excerpt:
        evidence["operator_semantics"] = excerpt[:800]
    taxonomy = _taxonomy_excerpt(taxonomy_doc, max_lines=12)
    if taxonomy:
        evidence["anomaly_taxonomy"] = taxonomy
    # truncate predictably: drop the least specific blocks first
    while len(json.dumps(evidence, ensure_ascii=False)) > max_chars:
        if evidence.get("anomaly_taxonomy"):
            evidence.pop("anomaly_taxonomy")
        elif evidence.get("operator_semantics"):
            evidence.pop("operator_semantics")
        elif evidence.get("idea_batch"):
            evidence.pop("idea_batch")
        elif len(evidence.get("global_history") or []) > 8:
            evidence["global_history"] = evidence["global_history"][:6]
        elif len(evidence.get("data_catalog") or []) > 2:
            evidence["data_catalog"] = evidence["data_catalog"][:2]
        elif evidence.get("field_cards") and len(evidence["field_cards"]) > 1:
            evidence["field_cards"].popitem()
        else:
            break
    return evidence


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


def debater_user(
    hypothesis: dict, idea: dict, expression: str, evidence: Optional[dict] = None
) -> str:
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
    if evidence:
        payload["additional_evidence"] = evidence
    return (
        "Review the implementation against the hypothesis. Evidence follows; "
        "`additional_evidence` (when present) contains EDA field evidence and "
        "earlier evaluations of this run that the expression agent did not "
        "see. Use it to challenge field misuse, duplication and data caveats.\n```json\n"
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

    def __init__(
        self,
        llm,
        enabled: bool = True,
        evidence: bool = False,
        field_cards_dir: Optional[Path] = None,
        evidence_level: str = "",
        agent1_dir: Optional[Path] = None,
        docs_dir: Optional[Path] = None,
        references_dir: Optional[Path] = None,
    ):
        self.llm = llm
        self.enabled = enabled
        level = str(evidence_level or ("field" if evidence else "none")).lower()
        if level not in ("none", "field", "rich"):
            level = "none"
        self.evidence_level = level
        self.evidence = level != "none"
        self.field_cards_dir = Path(field_cards_dir) if field_cards_dir else None
        self.agent1_dir = Path(agent1_dir) if agent1_dir else None
        self.docs_dir = Path(docs_dir) if docs_dir else None
        self.references_dir = Path(references_dir) if references_dir else None
        self._catalog_cache = None
        self._history_cache = None
        self._operator_cache = None
        self._taxonomy_cache = None
        self.last_source: Optional[str] = None

    @property
    def mode(self) -> str:
        return "llm" if getattr(self.llm, "available", False) else "offline-rules"

    def debate(
        self,
        hypothesis: dict,
        idea: dict,
        expression: str,
        prior_records: Optional[list[dict]] = None,
        idea_batch: Optional[dict] = None,
    ) -> dict:
        if not self.enabled:
            return {"verdict": "unknown", "source": "disabled"}
        evidence = None
        if self.evidence_level == "field":
            evidence = build_debate_evidence(
                expression, self.field_cards_dir, prior_records
            )
        elif self.evidence_level == "rich":
            evidence = build_rich_evidence(
                expression,
                field_cards_dir=self.field_cards_dir,
                prior_records=prior_records,
                idea_batch=idea_batch,
                catalog=self._catalog(),
                global_history=self._global_history(),
                operator_doc=self._operator_doc(),
                taxonomy_doc=self._taxonomy(),
            )
        if getattr(self.llm, "available", False):
            try:
                raw = self.llm.complete_json(
                    debater_system(),
                    debater_user(hypothesis, idea, expression, evidence=evidence),
                )
                normalised = self._normalise(raw, hypothesis, idea, expression)
                if normalised is not None:
                    return self._with_evidence_meta(normalised, expression, evidence, prior_records)
            except Exception:  # pragma: no cover - defensive: LLM errors fall back
                pass
        return self._with_evidence_meta(
            _offline_debate(hypothesis, idea, expression), expression, evidence, prior_records
        )

    def _catalog(self) -> dict:
        if self._catalog_cache is None:
            self._catalog_cache = load_field_catalog(self.agent1_dir)
        return self._catalog_cache

    def _global_history(self) -> list:
        if self._history_cache is None:
            self._history_cache = load_global_history()
        return self._history_cache

    def _operator_doc(self) -> str:
        if self._operator_cache is None:
            text = ""
            if self.docs_dir:
                path = Path(self.docs_dir) / "ts_operators.md"
                try:
                    text = path.read_text(encoding="utf-8")
                except OSError:
                    text = ""
            self._operator_cache = text
        return self._operator_cache

    def _taxonomy(self) -> str:
        if self._taxonomy_cache is None:
            text = ""
            if self.references_dir:
                path = Path(self.references_dir) / "anomaly_catalog.md"
                try:
                    text = path.read_text(encoding="utf-8")
                except OSError:
                    text = ""
            self._taxonomy_cache = text
        return self._taxonomy_cache

    def _with_evidence_meta(self, result: dict, expression: str, evidence, prior_records) -> dict:
        if evidence is None:
            return result
        evidence = evidence or {}
        enriched = dict(result)
        enriched["evidence"] = {
            "level": self.evidence_level,
            "fields": sorted(_expression_fields(expression)),
            "n_prior_evaluations": len(prior_records or []),
            "has_field_cards": bool(evidence.get("field_cards")),
            "has_data_catalog": bool(evidence.get("data_catalog")),
            "has_idea_batch": bool(evidence.get("idea_batch")),
            "has_global_history": bool(evidence.get("global_history")),
            "has_operator_semantics": bool(evidence.get("operator_semantics")),
            "has_anomaly_taxonomy": bool(evidence.get("anomaly_taxonomy")),
        }
        return enriched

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
