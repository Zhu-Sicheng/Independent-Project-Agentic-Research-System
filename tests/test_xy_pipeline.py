"""Merged pipeline: translation, in-sample isolation, display and feedback."""

import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from factorlab.data.panel import PanelStore
from factorlab.expr.validate import validate_expression
from factorlab.xy_pipeline import (
    FIELD_MAP,
    _slugify_title,
    display_labels,
    apply_llm_overrides,
    display_evaluation,
    hypothesis_from_idea,
    load_incremental,
    merge_records,
    round_improved,
    split_is_panel,
    translate_expression,
    write_feedback,
)


def make_panel(days: int = 2000, names: int = 30, seed: int = 5) -> PanelStore:
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2019-01-01", periods=days)
    cols = [f"S{i:02d}" for i in range(names)]
    close = pd.DataFrame(
        20 * np.exp(np.cumsum(rng.normal(0, 0.01, (days, names)), axis=0)),
        index=dates,
        columns=cols,
    )
    volume = pd.DataFrame(rng.lognormal(12, 0.3, (days, names)), index=dates, columns=cols)
    cap = pd.DataFrame(np.tile(np.linspace(1e8, 1e10, names), (days, 1)), index=dates, columns=cols)
    return PanelStore.from_dict(
        {
            "open": close * 0.999,
            "high": close * 1.01,
            "low": close * 0.99,
            "close": close,
            "volume": volume,
            "amount": close * volume,
            "cap": cap,
        }
    )


class TestTranslation(unittest.TestCase):
    def test_contract_fields_map_to_panel_fields(self):
        cases = {
            "-ts_returns(Adj_Close, 5)": "-ts_returns(close, 5)",
            "ts_returns(Adj_Close, 5) * (Adj_Volume / ts_mean(Adj_Volume, 20))":
                "ts_returns(close, 5) * (volume / ts_mean(volume, 20))",
            "-(Adj_High - Adj_Low) / Adj_Close": "-(high - low) / close",
            "-Adj_MktCap": "-cap",
            "-ts_zscore(Adj_Close, 20)": "-ts_zscore(close, 20)",
        }
        for raw, expected in cases.items():
            self.assertEqual(translate_expression(raw), expected)

    def test_field_call_syntax(self):
        self.assertEqual(translate_expression('field("Adj_Close")'), "close")

    def test_operator_names_are_untouched(self):
        expr = "ts_quantile(Adj_Close, 20, \"uniform\")"
        self.assertEqual(translate_expression(expr), 'ts_quantile(close, 20, "uniform")')

    def test_every_panel_field_has_an_identity_mapping(self):
        for name in ("returns", "log_returns", "amount", "adv20", "cap_rank",
                     "range", "close_position", "intraday_return", "overnight_return"):
            self.assertEqual(FIELD_MAP[name], name)


class TestWindows(unittest.TestCase):
    def test_agent_lookbacks_are_accepted(self):
        # Agent 3 budgets allow 1..252; our grid horizons are stricter, so the
        # merged pipeline validates with min_window=1 and no whitelist.
        report = validate_expression("-ts_std_dev(ts_returns(close, 1), 20)", strict_windows=False, min_window=1)
        self.assertTrue(report.ok, report.errors)
        self.assertEqual(report.windows, (20, 1))  # outer window first (pre-order)

    def test_default_validation_still_rejects_lookback_one(self):
        report = validate_expression("ts_returns(close, 1)")
        self.assertFalse(report.ok)


class TestIsolation(unittest.TestCase):
    def test_is_panel_is_cut_at_research_end(self):
        panel = make_panel()
        is_panel = split_is_panel(panel, "2020-12-31")
        self.assertLessEqual(is_panel.dates.max(), pd.Timestamp("2020-12-31"))
        self.assertGreater(panel.dates.max(), pd.Timestamp("2020-12-31"))

    def test_display_layer_is_the_only_place_with_oos(self):
        panel = make_panel()
        record = {
            "expression_id": "expr_demo",
            "expression": "-rank(ts_mean(close, 20))",
            "status": "evaluated",
            "decision": "accept",
            "is": {"metrics": {"sharpe": 1.0}, "config": {"decay": 0, "transform": "rank", "cap_filter": None, "windows": [20]}},
        }
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            updated = display_evaluation(panel, [record], "test", Path(tmp), verbose=False)
        self.assertIn("display", updated[0])
        segments = updated[0]["display"]["segments"]
        self.assertIn("is", segments)
        self.assertIn("oos", segments)
        self.assertIn("holdout", segments)
        self.assertIn("oos_sharpe", updated[0]["display"])

    def test_feedback_records_are_visible_to_the_agents(self):
        import sys

        root = Path(__file__).resolve().parents[1]
        sys.path.insert(0, str(root / "factorlab" / "agents"))
        from research.memory import ResearchMemory

        records = [
            {
                "status": "evaluated",
                "round": 0,
                "expression_id": "expr_demo",
                "expression": "-ts_returns(close, 5)",
                "idea_id": "idea_x",
                "decision": "optimize",
                "reasoning": "turnover too high",
                "suggested_changes": ["smooth"],
                "is": {"metrics": {"sharpe": 0.8, "turnover": 40.0}},
                "stability_is": {"flags": ["window_span_crosses_zero"]},
                "debate": {
                    "verdict": "concerns",
                    "economic_objection": "volume measures activity, not direction",
                    "logic_objection": "window is much longer than the claimed horizon",
                    "questions": ["why 252 days?"],
                    "source": "llm",
                },
                "_dataset_id": "ds_market",
                "_family": "short_term_reversal",
            }
        ]
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            db = Path(tmp) / "memory.sqlite3"
            written = write_feedback(db, records, "run_x", "2020-12-31")
            self.assertEqual(written, 1)
            memory = ResearchMemory(db)
            try:
                snapshot = memory.snapshot("2020-12-31", "2030-01-01T00:00:00+00:00", 10)
            finally:
                memory.close()
            payloads = [record["payload"] for record in snapshot.records]
            self.assertTrue(any(p.get("expression") == "-ts_returns(close, 5)" for p in payloads))
            feedback = next(p for p in payloads if p.get("expression"))
            self.assertNotIn("out_of_sample", json.dumps(feedback).lower())
            kinds = [record["kind"] for record in snapshot.records]
            self.assertIn("feedback", kinds)
            # the observation shown to the model keeps metrics/notes/failure_type
            observed = snapshot.observation(next(r for r in snapshot.records if r["kind"] == "feedback"))
            self.assertIn("metrics", observed["payload"])
            self.assertIn("notes", observed["payload"])
            self.assertEqual(observed["payload"]["split"], "development")
            # the debater objections travel with the feedback to Agent 3
            self.assertIn("Debater", observed["payload"]["notes"])
            self.assertIn("volume measures activity", observed["payload"]["notes"])
            # the raw record keeps the structured verdict (the model-visible
            # observation keeps the objections in `notes`)
            raw_feedback = next(r for r in snapshot.records if r["kind"] == "feedback")
            self.assertEqual(raw_feedback["payload"]["debate"]["verdict"], "concerns")


class TestFeedbackLimits(unittest.TestCase):
    def test_improvement_detection(self):
        self.assertTrue(round_improved(1.2, 0.8))
        self.assertTrue(round_improved(1.2, float("-inf")))
        self.assertFalse(round_improved(0.8, 0.8))
        self.assertFalse(round_improved(0.8, 0.9))
        self.assertFalse(round_improved(float("-inf"), 0.9))
        self.assertFalse(round_improved(None, 0.9))

    def test_llm_config_uses_bearer_auth_and_timeout(self):
        import os

        values = {"llm": {"base_url_env": "AGENT2_BASE_URL", "auth_header": "api-key"}}
        overridden = apply_llm_overrides(values)
        self.assertEqual(overridden["llm"]["auth_header"], "Authorization")
        self.assertGreaterEqual(overridden["llm"]["timeout_seconds"], 1)
        self.assertIn("base_url_env", overridden["llm"])
        os.environ.pop("FACTORLAB_AGENT_AUTH_HEADER", None)

    def test_agent_llm_env_mapping(self):
        import os
        import sys

        from factorlab.xy_pipeline import _export_agent_llm_env

        os.environ["DEEPSEEK_API_KEY"] = "test-key"
        os.environ["FACTORLAB_LLM_BASE_URL"] = "https://api.deepseek.com/v1"
        os.environ["FACTORLAB_LLM_MODEL"] = "deepseek-chat"
        _export_agent_llm_env()
        for index in (1, 2, 3):
            self.assertEqual(os.environ[f"AGENT{index}_BASE_URL"], "https://api.deepseek.com/v1")
            self.assertEqual(os.environ[f"AGENT{index}_API_KEY"], "test-key")
            self.assertEqual(os.environ[f"AGENT{index}_MODEL"], "deepseek-chat")


class TestIncrementalResults(unittest.TestCase):
    def test_merge_records_dedupes_by_canonical_expression(self):
        previous = [
            {"expression": "-ts_returns(close, 5)", "status": "evaluated"},
            {"expression": "ts_returns(close, 60)", "status": "evaluated"},
        ]
        new = [
            {"expression": "-ts_returns(close,5)", "status": "evaluated"},  # duplicate
            {"expression": "ts_returns(close, 20)", "status": "evaluated"},
        ]
        merged = merge_records(previous, new)
        self.assertEqual(len(merged), 3)
        self.assertEqual(merged[-1]["expression"], "ts_returns(close, 20)")

    def test_load_incremental_returns_seen_canonicals(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            path = Path(tmp) / "evaluations.json"
            path.write_text(
                json.dumps([{"expression": "-ts_returns(close, 5)", "status": "evaluated"}]),
                encoding="utf-8",
            )
            records, seen = load_incremental(path)
            self.assertEqual(len(records), 1)
            self.assertIn("-ts_returns(close, 5)", seen)
            self.assertEqual(load_incremental(Path(tmp) / "missing.json"), ([], set()))

    def test_result_store_upserts_and_revises(self):
        from factorlab.xy_results import load_evaluations, upsert_evaluations

        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            path = Path(tmp) / "evaluations.json"
            original = {
                "expression": "-rank(ts_mean(close, 20))",
                "status": "evaluated",
                "decision": "optimize",
                "is": {"metrics": {"sharpe": 0.9}},
                "display": {"segments": {"oos": {"sharpe": 0.2}}},
            }
            first = upsert_evaluations(path, [original], "run_a")
            self.assertEqual(first["inserted"], 1)
            changed = dict(original)
            changed["decision"] = "accept"
            second = upsert_evaluations(path, [changed], "run_a")
            self.assertEqual(second["updated"], 1)
            third = upsert_evaluations(path, [changed], "run_a")
            self.assertEqual(third["unchanged"], 1)
            records = load_evaluations(path)
            self.assertEqual(len(records), 1)
            self.assertEqual(records[0]["decision"], "accept")
            self.assertEqual(records[0]["revision"], 2)

    def test_result_store_events_index_and_publish(self):
        from factorlab.xy_results import (
            load_evaluations,
            publish_run,
            rebuild_index,
            record_events,
        )

        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            results = Path(tmp) / "xy"
            run_dir = results / "run_a"
            run_dir.mkdir(parents=True)
            record = {
                "expression": "-rank(ts_mean(close, 20))",
                "status": "evaluated",
                "decision": "optimize",
                "is": {"metrics": {"sharpe": 0.9}},
                "display": {"segments": {"is": {"sharpe": 0.9}, "oos": {"sharpe": 0.2}, "holdout": {"sharpe": 0.1}}},
            }
            (run_dir / "evaluations.json").write_text(json.dumps({"records": [record]}), encoding="utf-8")
            events = Path(tmp) / "events.jsonl"
            written = record_events(events, "run_a", [record])
            self.assertEqual(written, 1)
            record_events(events, "run_a", [record])
            self.assertEqual(len(events.read_text(encoding="utf-8").splitlines()), 2)
            index_stats = rebuild_index(results, Path(tmp) / "index.json", Path(tmp) / "results.csv")
            self.assertEqual(index_stats["n_records"], 1)
            self.assertTrue((Path(tmp) / "results.csv").exists())
            published = publish_run("run_a", results_dir=results, published_dir=Path(tmp) / "published", top=1)
            self.assertTrue((published / "README.md").exists())
            self.assertTrue((published / "summary.csv").exists())


class TestDisplayLabels(unittest.TestCase):
    def test_labels_use_hypothesis_and_factor_ordinals(self):
        ideas = {
            "idea_a": {"title": "Overnight reversal: open gap predicts negative returns"},
            "idea_b": {"title": "Volume shock reversal signal"},
        }
        records = [
            {"expression_id": "e1", "idea_id": "idea_a"},
            {"expression_id": "e2", "idea_id": "idea_b"},
            {"expression_id": "e3", "idea_id": "idea_a"},
        ]
        labels = display_labels(ideas, records)
        self.assertEqual(labels["e1"]["label"], "H01-F01")
        self.assertEqual(labels["e2"]["label"], "H02-F01")
        self.assertEqual(labels["e3"]["label"], "H01-F02")
        self.assertEqual(labels["e1"]["slug"], "overnight-reversal-open-gap")
        self.assertEqual(labels["e2"]["slug"], "volume-shock-reversal-signal")

    def test_chinese_titles_fall_back_to_ordinal_only(self):
        labels = display_labels({"idea": {"title": "日内收盘位置与短期反转"}}, [{"expression_id": "e1", "idea_id": "idea"}])
        self.assertEqual(labels["e1"]["label"], "H01-F01")
        self.assertEqual(labels["e1"]["slug"], "")

    def test_slugify_ignores_ids_and_formula_noise(self):
        self.assertEqual(_slugify_title("133 21-volume shock signal"), "volume-shock-signal")
        self.assertEqual(_slugify_title(""), "")


class TestHypothesis(unittest.TestCase):
    def test_idea_becomes_reviewer_hypothesis(self):
        idea = {
            "title": "短期反转",
            "family": "short_term_reversal",
            "mechanism": "temporary pressure",
            "signal_concept": "recent overextension",
            "expected_return_direction": "negative",
            "forecast_horizon_days": 5,
        }
        hypothesis = hypothesis_from_idea(idea)
        self.assertEqual(hypothesis["name"], "短期反转")
        self.assertEqual(hypothesis["family"], "short_term_reversal")
        self.assertEqual(hypothesis["expected_sign"], "negative")
        self.assertEqual(hypothesis["source"], "xy_agent2")


if __name__ == "__main__":
    unittest.main()
