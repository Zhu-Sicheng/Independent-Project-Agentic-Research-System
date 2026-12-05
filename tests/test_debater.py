"""Tests for the debater agent: practice-logic checks and pipeline wiring."""

import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from factorlab.agent4.evaluation import evaluate_is_candidates
from factorlab.config import LLMSettings
from factorlab.data.panel import PanelStore
from factorlab.debater import DebaterAgent, _offline_debate
from factorlab.xy_pipeline import split_is_panel


def make_panel(days: int = 260, names: int = 25) -> PanelStore:
    dates = pd.bdate_range("2020-01-01", periods=days)
    tickers = [f"S{i}" for i in range(names)]
    rng = np.random.default_rng(7)
    close = pd.DataFrame(
        20.0 * np.exp(np.cumsum(rng.normal(0.0, 0.01, size=(days, names)), axis=0)),
        index=dates,
        columns=tickers,
    )
    volume = pd.DataFrame(
        1e6 * np.exp(rng.normal(0.0, 0.3, size=(days, names))), index=dates, columns=tickers
    )
    return PanelStore.from_dict(
        {
            "open": close,
            "high": close * 1.01,
            "low": close * 0.99,
            "close": close,
            "volume": volume,
            "amount": close * volume,
            "cap": pd.DataFrame(
                np.tile(np.exp(np.linspace(18, 22, names)), (days, 1)),
                index=dates,
                columns=tickers,
            ),
        }
    )


def make_idea(**overrides) -> dict:
    idea = {
        "idea_id": "idea_1",
        "title": "Short-horizon liquidity pressure reversal",
        "family": "liquidity_shock_reversal",
        "dataset_id": "market_ohlcv",
        "mechanism": "Attention-driven buying creates temporary pressure that decays.",
        "signal_concept": "Abnormal recent activity after an up move.",
        "required_fields": ["close"],
        "expected_return_direction": "negative",
        "forecast_horizon_days": 5,
        "lookback_hint_days": [5, 20],
        "applicability": ["liquid US equities"],
        "failure_modes": ["genuine information events"],
    }
    idea.update(overrides)
    return idea


def make_hypothesis(idea: dict) -> dict:
    from factorlab.agent4.evaluation import hypothesis_from_idea

    return hypothesis_from_idea(idea)


class FakeLLM:
    def __init__(self, payload=None, available=True):
        self.payload = payload
        self.available = available
        self.calls = 0

    def complete_json(self, system, user, retries=2):
        self.calls += 1
        if self.payload is None:
            raise RuntimeError("no payload")
        return self.payload


class FakeOfflineLLM:
    available = False


class TestOfflineRules(unittest.TestCase):
    def test_clean_expression_is_sound(self):
        idea = make_idea()
        debate = _offline_debate(make_hypothesis(idea), idea, "ts_mean(close, 5)")
        self.assertEqual(debate["verdict"], "sound")
        self.assertEqual(debate["source"], "offline-rules")

    def test_missing_required_field_is_rejected(self):
        idea = make_idea(required_fields=["close", "volume"])
        debate = _offline_debate(make_hypothesis(idea), idea, "ts_mean(close, 5)")
        self.assertEqual(debate["verdict"], "reject")
        self.assertIn("volume", debate["economic_objection"])

    def test_window_far_from_horizon_is_flagged(self):
        idea = make_idea(forecast_horizon_days=5)
        debate = _offline_debate(make_hypothesis(idea), idea, "ts_mean(close, 252)")
        self.assertEqual(debate["verdict"], "concerns")
        self.assertIn("lookback", debate["logic_objection"])

    def test_single_field_expression_is_flagged(self):
        idea = make_idea()
        debate = _offline_debate(make_hypothesis(idea), idea, "close")
        self.assertEqual(debate["verdict"], "concerns")
        self.assertIn("raw field", debate["economic_objection"])


class TestDebaterAgent(unittest.TestCase):
    def test_llm_reply_is_normalised(self):
        llm = FakeLLM(
            {
                "verdict": "CONCERNS",
                "hypothesis_alignment": "direction is ambiguous",
                "economic_objection": "volume measures activity, not direction",
                "logic_objection": "window is much longer than the mechanism",
                "questions": ["why 252 days?", "what about crowding?", "is shorting feasible?"],
                "severity": 1.7,
                "suggested_fix": "use the recent 5-day activity ratio",
            }
        )
        debate = DebaterAgent(llm).debate(make_hypothesis(make_idea()), make_idea(), "ts_mean(close, 252)")
        self.assertEqual(debate["verdict"], "concerns")
        self.assertEqual(debate["source"], "llm")
        self.assertEqual(debate["severity"], 1.0)
        self.assertEqual(len(debate["questions"]), 3)

    def test_invalid_llm_reply_falls_back_to_rules(self):
        llm = FakeLLM({"verdict": "maybe"})
        debate = DebaterAgent(llm).debate(make_hypothesis(make_idea()), make_idea(), "close")
        self.assertEqual(debate["source"], "offline-rules")
        self.assertEqual(debate["verdict"], "concerns")

    def test_llm_exception_falls_back_to_rules(self):
        llm = FakeLLM(None)
        debate = DebaterAgent(llm).debate(make_hypothesis(make_idea()), make_idea(), "ts_mean(close, 5)")
        self.assertEqual(debate["source"], "offline-rules")
        self.assertEqual(debate["verdict"], "sound")

    def test_disabled_debater_returns_unknown(self):
        debate = DebaterAgent(FakeOfflineLLM(), enabled=False).debate(make_hypothesis(make_idea()), make_idea(), "close")
        self.assertEqual(debate["verdict"], "unknown")
        self.assertEqual(debate["source"], "disabled")


class FakeGridResult:
    n_evals = 1

    class _Best:
        metrics = {
            "sharpe": 1.2,
            "ann_return": 0.1,
            "turnover": 2.0,
            "max_drawdown": -0.12,
            "rank_ic": 0.01,
            "ic": 0.01,
        }

    best = _Best()

    def summary(self):
        return {
            "best": {
                "decay": 0,
                "transform": "none",
                "cap_filter": None,
                "windows": [5],
                "sharpe": 1.2,
                "ann_return": 0.1,
                "turnover": 2.0,
                "max_drawdown": -0.12,
                "rank_ic": 0.01,
                "ic": 0.01,
            },
            "n_evals": 1,
            "yearly": [],
            "share_positive_sharpe": 1.0,
        }


class FakeGrid:
    def __init__(self):
        self.specs = []

    def run_spec(self, spec):
        self.specs.append(spec)
        return FakeGridResult()


class FakeCritic:
    def __init__(self):
        self.extras = []

    def review(self, hypothesis, spec, grid, history, panel, max_rounds=1, stability=None, extra=None):
        self.extras.append(extra)
        return {
            "decision": "optimize",
            "reasoning": "plausible but needs work",
            "source": "fake",
            "suggested_changes": ["smooth"],
            "revised": None,
        }


class TestPipelineWiring(unittest.TestCase):
    def test_debate_is_attached_and_passed_to_the_reviewer(self):
        panel = make_panel()
        panel_is = split_is_panel(panel, "2020-11-01")
        idea = make_idea(required_fields=["close", "volume"])
        idea_id = idea["idea_id"]
        candidate = {
            "expression_id": "expr_1",
            "idea_id": idea_id,
            "expression": "ts_mean(close, 5)",
            "status": "research_validated",
            "hypothesis": make_hypothesis(idea),
        }
        grid = FakeGrid()
        critic = FakeCritic()
        debater = DebaterAgent(FakeOfflineLLM())
        records = evaluate_is_candidates(
            panel_is,
            [candidate],
            {idea_id: idea},
            set(),
            "run-test",
            0,
            grid,
            critic,
            max_rounds=2,
            verbose=False,
            debater=debater,
        )
        self.assertEqual(len(records), 1)
        record = records[0]
        self.assertEqual(record["status"], "evaluated")
        self.assertIn("debate", record)
        self.assertEqual(record["debate_verdict"], "reject")
        self.assertIsNotNone(critic.extras[0]["debate"])
        self.assertEqual(critic.extras[0]["debate"]["verdict"], "reject")

    def test_no_debater_keeps_the_old_record_shape(self):
        panel = make_panel()
        panel_is = split_is_panel(panel, "2020-11-01")
        idea = make_idea()
        candidate = {
            "expression_id": "expr_2",
            "idea_id": idea["idea_id"],
            "expression": "ts_mean(close, 5)",
            "status": "research_validated",
            "hypothesis": make_hypothesis(idea),
        }
        records = evaluate_is_candidates(
            panel_is,
            [candidate],
            {idea["idea_id"]: idea},
            set(),
            "run-test",
            0,
            FakeGrid(),
            FakeCritic(),
            max_rounds=2,
            verbose=False,
            debater=None,
        )
        self.assertEqual(records[0]["status"], "evaluated")
        self.assertNotIn("debate", records[0])


class TestEvidenceMode(unittest.TestCase):
    def _cards_dir(self, tmp: Path) -> Path:
        cards = tmp / "field_cards"
        cards.mkdir()
        (cards / "close.md").write_text(
            "# Field card: `close`\n\n"
            "## EDA evidence\n\n"
            "| source_field | dataset_id | semantic_role | factor_usage |\n"
            "|---|---|---|---|\n"
            "| Adj_Close | ds_a | price | candidate_requires_confirmation |\n"
            "| DlyClose | ds_b | price | candidate_requires_confirmation |\n\n"
            "## Backtest evidence (2)\n\n"
            "| run_id | expression | decision | is_sharpe |\n"
            "|---|---|---|---|\n"
            "| r1 | -ts_returns(close, 5) | accept | 1.20 |\n",
            encoding="utf-8",
        )
        return cards

    def test_build_debate_evidence_reads_cards_and_history(self):
        import tempfile

        from factorlab.debater import build_debate_evidence

        with tempfile.TemporaryDirectory() as tmp:
            cards = self._cards_dir(Path(tmp))
            evidence = build_debate_evidence(
                "ts_mean(close, 5)",
                field_cards_dir=cards,
                prior_records=[
                    {
                        "expression": "-ts_returns(close, 5)",
                        "decision": "optimize",
                        "debate": {"verdict": "concerns"},
                        "is": {"metrics": {"sharpe": 0.8}},
                    }
                ],
            )
        self.assertIn("field_cards", evidence)
        self.assertIn("close", evidence["field_cards"])
        self.assertTrue(any("price" in row for row in evidence["field_cards"]["close"]["eda"]))
        self.assertEqual(evidence["earlier_evaluations_in_this_run"][0]["decision"], "optimize")

    def test_evidence_is_included_in_the_llm_prompt(self):
        from factorlab.debater import DebaterAgent

        class CapturingLLM(FakeLLM):
            def __init__(self):
                super().__init__({"verdict": "concerns", "severity": 0.3})
                self.last_user = ""

            def complete_json(self, system, user, retries=2):
                self.last_user = user
                return super().complete_json(system, user, retries)

        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            cards = self._cards_dir(Path(tmp))
            llm = CapturingLLM()
            agent = DebaterAgent(llm, evidence=True, field_cards_dir=cards)
            agent.debate(
                make_hypothesis(make_idea()),
                make_idea(),
                "ts_mean(close, 5)",
                prior_records=[{"expression": "x", "decision": "abandon", "is": {"metrics": {}}}],
            )
        self.assertIn('"additional_evidence":', llm.last_user)
        self.assertIn('"field_cards"', llm.last_user)
        self.assertIn("price", llm.last_user)

    def test_plain_debater_has_no_extra_evidence(self):
        from factorlab.debater import DebaterAgent

        class CapturingLLM(FakeLLM):
            def __init__(self):
                super().__init__({"verdict": "sound", "severity": 0.0})
                self.last_user = ""

            def complete_json(self, system, user, retries=2):
                self.last_user = user
                return super().complete_json(system, user, retries)

        llm = CapturingLLM()
        DebaterAgent(llm).debate(make_hypothesis(make_idea()), make_idea(), "ts_mean(close, 5)")
        self.assertNotIn('"additional_evidence":', llm.last_user)
        self.assertNotIn('"field_cards"', llm.last_user)


class TestRichEvidence(unittest.TestCase):
    def test_rich_level_includes_catalog_ideas_operators_taxonomy(self):
        import tempfile

        from factorlab.debater import DebaterAgent

        class CapturingLLM(FakeLLM):
            def __init__(self):
                super().__init__({"verdict": "concerns", "severity": 0.4})
                self.last_user = ""

            def complete_json(self, system, user, retries=2):
                self.last_user = user
                return super().complete_json(system, user, retries)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cards = root / "field_cards"
            cards.mkdir()
            (cards / "close.md").write_text(
                "# Field card: `close`\n\n## EDA evidence\n\n"
                "| source_field | dataset_id | semantic_role |\n|---|---|---|\n"
                "| Adj_Close | ds_a | price |\n\n## Backtest evidence (1)\n\n"
                "| run_id | expression | decision | is_sharpe |\n|---|---|---|---|\n"
                "| r1 | -ts_returns(close, 5) | accept | 1.1 |\n",
                encoding="utf-8",
            )
            agent1 = root / "agent1"
            agent1.mkdir()
            (agent1 / "field_catalog.csv").write_text(
                "name,dataset_id,semantic_role,factor_usage,unit,missing_fraction,blocking_reasons\n"
                "Adj_Close,ds_a,price,candidate_requires_confirmation,-,0.01,point_in_time_not_verified\n",
                encoding="utf-8",
            )
            docs = root / "docs"
            docs.mkdir()
            (docs / "ts_operators.md").write_text(
                "| ts_mean | mean of the last window |\n| ts_zscore | z-score over window |\n",
                encoding="utf-8",
            )
            refs = root / "refs"
            refs.mkdir()
            (refs / "anomaly_catalog.md").write_text(
                "## Momentum\n- continuation\n## Short-term reversal\n- overreaction\n",
                encoding="utf-8",
            )
            llm = CapturingLLM()
            agent = DebaterAgent(
                llm,
                evidence_level="rich",
                field_cards_dir=cards,
                agent1_dir=agent1,
                docs_dir=docs,
                references_dir=refs,
            )
            result = agent.debate(
                make_hypothesis(make_idea()),
                make_idea(),
                "ts_mean(close, 5)",
                idea_batch={"idea_1": make_idea()},
            )
        user = llm.last_user
        self.assertIn('"data_catalog":', user)
        self.assertIn('"idea_batch":', user)
        self.assertIn('"operator_semantics":', user)
        self.assertIn('"anomaly_taxonomy":', user)
        self.assertIn("Momentum", user)
        self.assertEqual(result["evidence"]["level"], "rich")
        self.assertTrue(result["evidence"]["has_data_catalog"])
        self.assertTrue(result["evidence"]["has_operator_semantics"])

    def test_field_level_has_no_rich_blocks(self):
        from factorlab.debater import DebaterAgent

        class CapturingLLM(FakeLLM):
            def __init__(self):
                super().__init__({"verdict": "sound", "severity": 0.0})
                self.last_user = ""

            def complete_json(self, system, user, retries=2):
                self.last_user = user
                return super().complete_json(system, user, retries)

        llm = CapturingLLM()
        DebaterAgent(llm, evidence_level="field").debate(
            make_hypothesis(make_idea()), make_idea(), "ts_mean(close, 5)"
        )
        self.assertNotIn('"data_catalog":', llm.last_user)
        self.assertNotIn('"anomaly_taxonomy":', llm.last_user)


if __name__ == "__main__":
    unittest.main()
