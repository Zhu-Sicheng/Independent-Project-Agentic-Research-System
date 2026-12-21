import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

import numpy as np
import pandas as pd

from agent1.agent import tool_definitions
from agent1.core import Config
from agent1.llm import ModelConnectionError
from agent6.manager import DECISION_ATTEMPTS, ResearchManager, round_evidence
from agent6.pipeline import PipelineOptions, stage_settings
from agent6.run_state import LiveRun, public_message, read_events
from backtests.config import BacktestSettings, GridConfig, SampleSplit
from backtests.coverage import coverage_report
from backtests.engine import BacktestError, run_backtest
from backtests.expressions import FactorSpec
from backtests.grid import GridSearch
from backtests.ic import forward_return_labels, ic_decay
from backtests.panel import PanelStore
from backtests.split import SplitMasks, segment_metrics, signal_window_mask
from research.common import ExpressionConfig, IdeaConfig, PROJECT_ROOT
from research.expressions import ExpressionCompiler
from research.gateway import build_client
from research.memory import ResearchMemory, recent_records
from research.operators import OperatorRegistry


class BacktestBoundaryTests(unittest.TestCase):
    def test_signal_pnl_and_turnover_share_the_same_return_date(self):
        dates = pd.date_range("2020-01-01", periods=4)
        close = pd.DataFrame({"a": [100, 110, 121, 133.1], "b": [100, 100, 100, 100]}, index=dates)
        panel = PanelStore({"close": close}, {}, close.notna())
        factor = pd.DataFrame({"a": [1.0] * 4, "b": [-1.0] * 4}, index=dates)
        result = run_backtest(factor, panel, BacktestSettings(delay=2, cost_bps=10, min_names=2))
        self.assertTrue(result.pnl.iloc[:2].isna().all())
        self.assertAlmostEqual(result.pnl.iloc[2], 0.049)
        self.assertAlmostEqual(result.pnl.iloc[3], 0.05)
        self.assertEqual(result.turnover.tolist(), [0, 0, 0.5, 0])

    def test_ic_excludes_signals_that_end_in_another_split(self):
        dates = pd.date_range("2020-01-01", periods=5)
        pnl = pd.Series([0.01] * 5, index=dates)
        ic = pd.Series([0.2, 0.4, 0.9, 0.7, 0.8], index=dates)
        mask = pd.Series([True, True, True, False, False], index=dates)
        metrics = segment_metrics(pnl, pnl * 0, ic, None, SplitMasks({"is": mask, "oos": ~mask}), delay=2)
        self.assertAlmostEqual(metrics["is"]["rank_ic"], 0.2)
        self.assertTrue(pd.isna(metrics["oos"]["rank_ic"]))

    def test_forward_labels_start_after_entry_compound_and_require_complete_returns(self):
        dates = pd.date_range("2020-01-01", periods=6)
        daily = pd.DataFrame({"a": [0.9, 0.8, 0.1, 0.2, np.nan, 0.1],
                              "b": [0.9, 0.8, 0.1, -1.0, 0.2, 0.1]}, index=dates)
        self.assertAlmostEqual(forward_return_labels(daily, 2, 1).iloc[0]["a"], 0.1)
        labels = forward_return_labels(daily, 2, 2)
        self.assertAlmostEqual(labels.iloc[0]["a"], 0.32)
        self.assertEqual(labels.iloc[0]["b"], -1)
        self.assertTrue(pd.isna(labels.iloc[1]["a"]))
        self.assertTrue(labels.iloc[-3:].isna().all().all())
        mask = pd.Series([True, False, True, True, True, False], index=dates)
        self.assertEqual(signal_window_mask(mask, 2).tolist(), [False, False, True, False, False, False])

    def test_future_perturbations_cannot_change_earlier_ic_decay_segments(self):
        rng = np.random.default_rng(21)
        dates = pd.bdate_range("2020-01-01", periods=90)
        factor = pd.DataFrame(rng.normal(size=(90, 12)), index=dates)
        returns = pd.DataFrame(rng.normal(scale=0.01, size=(90, 12)), index=dates)
        masks = SplitMasks({name: pd.Series(np.arange(90) // 30 == index, index=dates)
                            for index, name in enumerate(("is", "oos", "holdout"))}, {})
        baseline = ic_decay(factor, returns, masks, delay=2, min_names=10, forecast_horizon=7)
        changed = returns.copy()
        changed.loc[~masks.masks["is"]] *= -10
        changed_is = ic_decay(factor, changed, masks, delay=2, min_names=10, forecast_horizon=7)
        self.assertEqual(baseline["segments"]["is"], changed_is["segments"]["is"])
        changed = returns.copy()
        changed.loc[masks.masks["holdout"]] *= -10
        changed_oos = ic_decay(factor, changed, masks, delay=2, min_names=10, forecast_horizon=7)
        self.assertEqual(baseline["segments"]["oos"], changed_oos["segments"]["oos"])
        for row in baseline["segments"]["is"]:
            self.assertEqual(row["rank_ic_days"], 30 - (2 + row["horizon"] - 1))

    def test_single_asset_uses_time_series_correlation(self):
        dates = pd.bdate_range("2020-01-01", periods=30)
        signal = pd.DataFrame({"spy": np.arange(30, dtype=float)}, index=dates)
        fwd = signal.shift(2) / 1000
        masks = SplitMasks({"is": pd.Series(True, index=dates)}, {})
        report = ic_decay(signal, fwd, masks, delay=2, min_names=10, single_asset=True)
        one_day = report["segments"]["is"][0]
        self.assertEqual(report["method"], "time_series")
        self.assertAlmostEqual(one_day["rank_ic"], 1)
        self.assertAlmostEqual(one_day["pearson_ic"], 1)
        self.assertEqual(one_day["n_days"], 28)

    def test_grid_tie_break_and_objective_never_use_validation_data(self):
        dates = pd.bdate_range("2020-01-01", periods=80)
        close = pd.DataFrame({"a": 100 * (1.005 ** np.arange(80)), "b": 120 * (1.003 ** np.arange(80))}, index=dates)
        panel = PanelStore({"close": close}, {}, close.notna())
        factor = pd.DataFrame(1.0, index=dates, columns=close.columns)
        factor.iloc[40:, 0] = np.tile([2.0, 10.0], 20)
        split = SampleSplit(train_end=dates[39].date().isoformat())
        settings = BacktestSettings(delay=2, neutralize=False, min_names=2, compute_ic=False, compute_subuniverse=False)
        for objective in ("sharpe", "ann_vol"):
            with self.subTest(objective=objective):
                grid = GridSearch(panel, GridConfig(decays=(0,), transforms=("none", "sign"), cap_filters=(None,),
                                                    objective=objective), settings, split)
                result = grid.run_matrix(factor)
                table = result.table.set_index("transform")
                self.assertGreater(table.loc["none", "turnover"], table.loc["sign", "turnover"])
                self.assertEqual(table.loc["none", "turnover_is"], table.loc["sign", "turnover_is"])
                self.assertEqual(result.best_row["transform"], "none")

    def test_missing_held_return_is_unpriced_and_zero_delay_is_rejected(self):
        dates = pd.bdate_range("2020-01-01", periods=5)
        close = pd.DataFrame({"a": [100, 105, 110, 115, 120], "b": [100, 105, np.nan, 105, 108]}, index=dates)
        panel = PanelStore({"close": close}, {}, close.notna())
        factor = pd.DataFrame({"a": 1.0, "b": -1.0}, index=dates)
        settings = BacktestSettings(delay=2, min_names=2)
        result = run_backtest(factor, panel, settings)
        self.assertTrue(pd.isna(result.pnl.iloc[2]))
        self.assertGreater(result.metrics["missing_held_returns"], 0)
        with self.assertRaises(BacktestError):
            run_backtest(factor, panel, settings.replace(delay=0))

    def test_grid_prefers_valid_coverage_and_reports_thin_and_idle_days(self):
        dates = pd.bdate_range("2020-01-01", periods=100)
        close = pd.DataFrame({"a": 100 + np.arange(100), "b": 100.0}, index=dates)
        panel = PanelStore({"close": close}, {}, close.notna())
        factor = pd.DataFrame({"a": 2.0, "b": 1.0}, index=dates)
        settings = BacktestSettings(min_names=2, max_flat_days=5, compute_subuniverse=False)
        grid = GridConfig(decays=(0,), transforms=("sign", "none"), cap_filters=(None,))
        result = GridSearch(panel, grid, settings).run_matrix(factor)
        self.assertEqual(result.best.settings.transform, "none")
        self.assertEqual(result.table["coverage_valid"].tolist(), [True, False])
        factor.iloc[-8:, 1] = np.nan
        result = GridSearch(panel, grid, settings).run_matrix(factor)
        report = coverage_report(result.best.activity, settings)
        self.assertFalse(report["valid"])
        self.assertEqual(report["thin_days"], 7)
        self.assertEqual(report["max_flat_days"], 7)
        self.assertEqual(len(report["warnings"]), 2)
        self.assertTrue(coverage_report(result.best.activity, settings.replace(max_flat_days=7))["valid"])

    def test_legacy_eda_sample_does_not_select_the_backtest_universe(self):
        options = PipelineOptions.from_dict({"max_symbols": 3, "panel_mode": "selected"})
        self.assertEqual(options.panel_mode, "full")
        self.assertEqual(options.min_names, 20)

    def test_window_substitution_preserves_original_field_and_return_mode(self):
        compiler = ExpressionCompiler(OperatorRegistry(PROJECT_ROOT / "ts_operators.md"), ExpressionConfig())
        fields = {"DlyRetx": {"factor_usage": "eligible", "semantic_role": "numeric_unknown"}}
        spec = FactorSpec("ts_returns(DlyRetx, d=+5, mode=0)", compiler, fields)
        self.assertEqual(spec.windows(), (5,))
        adjusted = spec.compile(spec.with_windows((20,)))
        self.assertEqual(adjusted.metadata["canonical"], "ts_returns(DlyRetx, 20, 0)")


class IntegrationBoundaries(unittest.TestCase):
    def test_twenty_idea_limit_reaches_all_configuration_layers(self):
        self.assertEqual(PipelineOptions.from_dict({}).ideas_per_round, 20)
        self.assertEqual(IdeaConfig.from_dict(stage_settings(2)).max_ideas, 20)
        self.assertEqual(PipelineOptions.from_dict({"ideas_per_round": 20}).ideas_per_round, 20)
        with self.assertRaises(ValueError):
            PipelineOptions.from_dict({"ideas_per_round": 21})
        with self.assertRaises(ValueError):
            IdeaConfig.from_dict({"max_ideas": 21})

    def test_manager_uses_checked_parent_plan_if_model_replies_stay_invalid(self):
        class Model:
            calls = 0
            def complete(self, messages, tools):
                self.calls += 1
                return {"message": {"content": "A reply without a structured decision."}}

        model = Model()
        evidence = {"ideas": [], "best_sharpe_by_dataset": {}, "outcomes": [], "expressions": 0, "feedback_written": 0}
        parents = [{"dataset_id": "d", "family": "trend", "expression": "close"}]
        decision = ResearchManager("Develop the trend signal", 2, client=model).decide(1, evidence, {}, [], [], refinement_targets=parents)
        self.assertEqual(model.calls, DECISION_ATTEMPTS)
        self.assertEqual(decision["action"], "continue")
        self.assertEqual(decision["refinement_targets"], parents)
        self.assertEqual(decision["source"], "local_rules_after_invalid_model")

    def test_anthropic_summary_recovery_uses_messages_and_preserves_usage(self):
        environment = {"ANTHROPIC_BASE_URL": "https://example.invalid", "ANTHROPIC_AUTH_TOKEN": "test-secret",
                       "ANTHROPIC_MODEL": "test-model"}
        client = build_client(1, {"max_output_tokens": 1, "max_total_tokens": 1}, environment)
        messages = [{"role": "system", "content": "Summarize EDA"}, {"role": "user", "content": "Verified facts"}]
        response = {"role": "assistant", "content": [{
            "type": "tool_use", "id": "tool_1", "name": "finish_eda", "input": {"findings": []},
        }], "usage": {"input_tokens": 20, "cache_creation_input_tokens": 7, "cache_read_input_tokens": 50, "output_tokens": 8}}
        with patch("urllib.request.urlopen", return_value=io.BytesIO(json.dumps(response).encode())) as request:
            result = client.complete(messages, tool_definitions()[-1:], recover_summary=True)
        sent = request.call_args.args[0]
        payload = json.loads(sent.data)
        self.assertEqual(sent.full_url, "https://example.invalid/v1/messages")
        self.assertEqual(sent.get_header("Anthropic-version"), "2023-06-01")
        self.assertEqual(payload["messages"], messages[-1:])
        self.assertEqual(payload["tool_choice"], {"type": "tool", "name": "finish_eda"})
        self.assertNotIn("max_tokens", payload)
        self.assertNotIn("max_completion_tokens", payload)
        self.assertEqual(json.loads(result["message"]["tool_calls"][0]["function"]["arguments"]), {"findings": []})
        self.assertEqual(client.total_tokens, 85)
        not_found = HTTPError(sent.full_url, 404, "Not Found", {}, io.BytesIO())
        with patch("urllib.request.urlopen", side_effect=not_found):
            with self.assertRaisesRegex(ModelConnectionError, "HTTP 404"):
                client.complete(messages, tool_definitions()[-1:], recover_summary=True)

    def test_model_stages_ignore_legacy_token_caps_and_record_usage(self):
        environment = {"ANTHROPIC_BASE_URL": "https://example.invalid", "ANTHROPIC_AUTH_TOKEN": "test-secret",
                       "ANTHROPIC_MODEL": "test-model"}
        legacy = {"max_total_tokens": 160000, "max_output_tokens": 3000, "token_parameter": "max_completion_tokens"}
        response = {"choices": [{"message": {"role": "assistant", "content": "Test"}}], "usage": {"total_tokens": 210000}}
        data = json.dumps(response).encode()
        for stage, config_type in ((1, Config), (2, IdeaConfig), (3, ExpressionConfig), (6, None)):
            with self.subTest(stage=stage):
                config = stage_settings(stage) if config_type else {}
                settings = config.get("llm", {})
                self.assertFalse(settings.keys() & legacy.keys())
                if config_type:
                    self.assertEqual(config_type.from_dict({**config, "llm": {**settings, **legacy}}).llm, settings)
                client = build_client(stage, {**settings, **legacy}, environment)
                with patch("urllib.request.urlopen", side_effect=[io.BytesIO(data), io.BytesIO(data)]) as requests:
                    client.complete([], [])
                    result = client.complete([], [])
                self.assertEqual(requests.call_count, 2)
                for sent in requests.call_args_list:
                    self.assertFalse(json.loads(sent.args[0].data).keys() & {"max_tokens", "max_completion_tokens"})
                self.assertEqual(result["usage"]["total_tokens"], 210000)
                self.assertEqual(client.total_tokens, 420000)

    def test_manager_receives_only_is_evidence_and_returns_next_directives(self):
        class Model:
            def complete(self, messages, tools):
                self.context = json.loads(messages[-1]["content"])
                arguments = {"action": "continue", "reason": "还有量价确认未覆盖", "batch_summary": "完成初轮反转。",
                             "next_objectives": ["检验不同成交活跃度下的延续"], "target_families": ["volume_price_confirmation"]}
                return {"message": {"tool_calls": [{"function": {"name": "decide_next_round", "arguments": json.dumps(arguments)}}]}}

        idea = {"idea_id": "i", "dataset_id": "d", "family": "reversal", "title": "反转", "mechanism": "短期反转",
                "forecast_horizon_days": 5, "required_fields": ["close"], "field_blockers": {}, "failure_modes": ["趋势"]}
        records = [{"dataset_id": "d", "family": "reversal", "status": "evaluated", "is": {"metrics": {"sharpe": 0.4, "active_days": 120}},
                    "display": {"segments": {"holdout": {"sharpe": 99123}}}}]
        evidence = round_evidence({"ideas": [idea], "status": "completed"}, {"expressions": [], "status": "completed"}, records, 1)
        client = Model()
        manager = ResearchManager("比较反转和放量", 2, client=client)
        result = manager.decide(1, evidence, {"status": "completed"}, [("d", "volume_price_confirmation")], [{"record_id": "m"}])
        self.assertEqual(client.context["objective"], "比较反转和放量")
        self.assertNotIn("99123", json.dumps(client.context))
        self.assertEqual(client.context["knowledge_snapshot"], [{"record_id": "m"}])
        self.assertEqual(result["next_objectives"], ["检验不同成交活跃度下的延续"])
        self.assertEqual(manager.decide(2, evidence, {}, [], [])["action"], "stop")

    def test_development_memory_and_dashboard_share_committed_rows(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "records.db"
            memory = ResearchMemory(path)
            try:
                for split in ("development", "validation", "final_test"):
                    memory.append(kind="feedback", run_id="r", logical_id=split, dataset_id="d", family="f",
                                  data_end="2020-01-01", available_at="2020-01-02T00:00:00+00:00",
                                  split=split, outcome="inconclusive", payload={"notes": split})
                snapshot = memory.snapshot("2020-12-31", "2020-12-31T00:00:00+00:00", development_only=True)
                self.assertEqual([row["split"] for row in snapshot.records], ["development"])
            finally:
                memory.close()
            page = recent_records(path, kind="feedback", limit=2)
            self.assertEqual(page["counts"], {"feedback": 3})
            self.assertEqual([row["split"] for row in recent_records(path, before=page["next_cursor"])["records"]], ["development"])

    def test_gateway_fallback_and_browser_event_redaction(self):
        names = {"ANTHROPIC_BASE_URL": "https://example.invalid/", "ANTHROPIC_AUTH_TOKEN": "test-secret", "ANTHROPIC_MODEL": "test-model"}
        client = build_client(6, {}, names)
        self.assertEqual(client.base_url, "https://example.invalid/v1")
        self.assertEqual(client.settings["auth_header"], "Authorization")
        with tempfile.TemporaryDirectory() as directory:
            run = LiveRun(Path(directory), {})
            run.secrets = (names["ANTHROPIC_AUTH_TOKEN"],)
            message = public_message({"content": "<think>internal</think>visible test-secret", "reasoning_content": "private"})
            run.event(6, "model_response", message=message)
            result = read_events(run.root / "events.jsonl")
            self.assertEqual(result["events"][0]["payload"]["message"]["content"], "visible [credential]")
            self.assertEqual(read_events(run.root / "events.jsonl", result["cursor"])["events"], [])


if __name__ == "__main__":
    unittest.main()
