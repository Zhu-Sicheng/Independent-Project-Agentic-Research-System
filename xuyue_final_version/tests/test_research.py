"""Behavioral tests for hypotheses, memory isolation, AST safety and numerical previews."""

from __future__ import annotations

import dataclasses
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd

from agent1.agent import EDAAgent
from agent1.core import Config, discover, dump_json, read_json, sha256_file
from agent1.reporting import publish
from agent1.runtime import RunContext, create_run_dir
from agent2.agent import IDEA_PROPERTIES, IdeaAgent
from agent3.agent import ExpressionAgent
from research.common import EDABundle, ExpressionConfig, IdeaConfig, PROJECT_ROOT
from research.expressions import ExpressionCompiler
from research.library import FactorLibrary, make_card
from research.memory import ResearchMemory
from research.operators import OperatorRegistry
from research.validation import FactorValidator


class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.memory = ResearchMemory(Path(self.directory.name) / "memory.sqlite3")

    def tearDown(self):
        self.memory.close()
        self.directory.cleanup()

    def record(self, identity, data_end="2019-12-31", available="2020-01-01T00:00:00Z", split="development", outcome="positive"):
        return self.memory.append(kind="feedback", run_id="eval_" + identity, logical_id=identity, dataset_id="d1", family="reversal",
            data_end=data_end, available_at=available, split=split, outcome=outcome, payload={"note": identity})

    def test_both_time_axes_and_final_test_are_filtered(self):
        visible = self.record("visible")
        self.record("future_data", data_end="2022-01-01", available="2022-01-02T00:00:00Z")
        self.record("future_knowledge", available="2024-01-01T00:00:00Z")
        self.record("final", split="final_test")
        snapshot = self.memory.snapshot("2020-12-31", "2021-01-01T00:00:00Z")
        self.assertEqual(set(snapshot.by_id), {visible})

    def test_snapshot_does_not_change_after_writes(self):
        first = self.record("first")
        snapshot = self.memory.snapshot("2020-12-31", "2021-01-01T00:00:00Z")
        second = self.record("second")
        self.assertIn(first, snapshot.by_id)
        self.assertNotIn(second, snapshot.by_id)

    def test_append_is_idempotent_and_does_not_overwrite(self):
        first = self.record("same")
        self.assertEqual(first, self.record("same"))
        with self.assertRaisesRegex(ValueError, "different content"):
            self.memory.append(kind="feedback", run_id="eval_same", logical_id="same", dataset_id="d1", family="reversal",
                data_end="2019-12-31", available_at="2020-01-01T00:00:00Z", outcome="positive", split="development", payload={"note": "changed"})
        with self.assertRaisesRegex(ValueError, "different content"):
            self.memory.append(kind="feedback", run_id="eval_same", logical_id="same", dataset_id="d1", family="reversal",
                data_end="2019-12-31", available_at="2020-01-01T00:00:00Z", outcome="positive", split="final_test", payload={"note": "same"})

    def test_search_reserves_failed_examples(self):
        self.record("winner1")
        self.record("loser", outcome="negative")
        self.record("winner2")
        records = self.memory.snapshot("2020-12-31", "2021-01-01T00:00:00Z").search(limit=2)
        self.assertEqual({r["outcome"] for r in records}, {"positive", "negative"})

    def test_proposals_cannot_masquerade_as_measured_alpha(self):
        with self.assertRaisesRegex(ValueError, "cannot label"):
            self.memory.append(kind="idea", run_id="r", logical_id="i", dataset_id="d", family="f",
                data_end="2019-01-01", payload={}, outcome="positive")

    def test_model_memory_observation_omits_bulk_provenance(self):
        self.memory.append(kind="expression", run_id="r1", logical_id="x1", dataset_id="d1", family="f1",
            data_end="2019-12-31", available_at="2020-01-01T00:00:00Z", payload={"expression": "-close",
                "numerical_validation": {"passed": True, "coverage": 0.9, "scope": {"huge_sources": ["x"] * 1000}}})
        snapshot = self.memory.snapshot("2020-12-31", "2021-01-01T00:00:00Z")
        observation = snapshot.search()[0]
        self.assertEqual(observation["payload"]["expression"], "-close")
        self.assertEqual(observation["payload"]["numerical_validation"]["coverage"], 0.9)
        self.assertNotIn("huge_sources", json.dumps(observation))
        self.assertIn("huge_sources", json.dumps(snapshot.records[0]))

    def test_feedback_rejects_nonfinite_metrics(self):
        payload = {"evaluation_id": "e1", "expression_id": "x1", "dataset_id": "d1", "family": "f",
            "evaluation_end": "2019-12-31", "available_at": "2020-01-01T00:00:00Z", "split": "development",
            "outcome": "positive", "failure_type": "none", "metrics": {"ic": float("nan")}, "notes": "external test"}
        with self.assertRaisesRegex(ValueError, "finite"):
            self.memory.import_feedback(payload, Path("fixture.json"))


class ExpressionCompilerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = OperatorRegistry(PROJECT_ROOT / "ts_operators.md")
        cls.config = ExpressionConfig()
        cls.compiler = ExpressionCompiler(cls.registry, cls.config)
        cls.fields = {"close": {"factor_usage": "eligible", "semantic_role": "price"},
                      "open": {"factor_usage": "eligible", "semantic_role": "price"},
                      "volume": {"factor_usage": "eligible", "semantic_role": "volume"}}

    def test_arbitrary_python_syntax_is_rejected(self):
        for expression in ("__import__('os').system('x')", "close.values", "close[0]", "[x for x in close]", "(lambda x:x)(close)", "close ** 200", "ts_mean(close, **{})"):
            with self.subTest(expression=expression), self.assertRaises(ValueError):
                self.compiler.compile(expression, self.fields)

    def test_negative_dynamic_and_huge_windows_are_rejected(self):
        for expression in ("ts_returns(close, -1)", "ts_mean(close, 2+3)", "ts_mean(close, 99999)", "ts_mean(close, True)", "ts_std_dev(close, 1)"):
            with self.subTest(expression=expression), self.assertRaises(ValueError):
                self.compiler.compile(expression, self.fields)

    def test_disabled_undefined_helper_cannot_be_called(self):
        self.assertIn("ts_entropy", self.registry.disabled)
        with self.assertRaisesRegex(ValueError, "incomplete"):
            self.compiler.compile("ts_entropy(close, 20)", self.fields)

    def test_dimensions_prevent_price_plus_volume(self):
        with self.assertRaisesRegex(ValueError, "dimensions"):
            self.compiler.compile("close + volume", self.fields)
        compiled = self.compiler.compile("(close-open)/open", self.fields)
        self.assertEqual(compiled.info.dimension, {})

    def test_lookback_counts_nested_returns_and_execution_lag(self):
        compiled = self.compiler.compile("-ts_std_dev(ts_returns(close, 1), 20)", self.fields)
        self.assertEqual(compiled.metadata["warmup_rows_before_execution_lag"], 21)
        self.assertEqual(compiled.metadata["execution_lag"], 1)
        ema = self.compiler.compile("ts_ema(close, 20)", self.fields)
        self.assertIsNone(ema.metadata["finite_lookback_rows"])

    def test_canonicalization_detects_commutative_duplicates(self):
        first = self.compiler.compile("2 * close", self.fields)
        second = self.compiler.compile("close * 2", self.fields)
        self.assertEqual(first.metadata["structural_hash"], second.metadata["structural_hash"])
        first = self.compiler.compile("safe_div(close, open)", self.fields)
        second = self.compiler.compile("close / open", self.fields)
        self.assertEqual(first.metadata["structural_hash"], second.metadata["structural_hash"])

    def test_no_cross_security_or_future_value_use(self):
        index = pd.date_range("2020-01-01", periods=8, tz="UTC")
        panel = pd.DataFrame({"A": [10, 11, 12, 13, 14, 15, 16, 17], "B": [1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700]}, index=index)
        compiled = self.compiler.compile("ts_returns(close, 1)", self.fields)
        result = compiled.evaluate({"close": panel})
        np.testing.assert_allclose(result["A"], result["B"], equal_nan=True)
        future_changed = panel.copy()
        future_changed.iloc[-1] *= 1000
        changed = compiled.evaluate({"close": future_changed})
        pd.testing.assert_frame_equal(result.iloc[:-1], changed.iloc[:-1])

    def test_full_warmup_and_zero_denominators(self):
        panel = pd.DataFrame({"A": [1.0, 2.0, 3.0, 4.0, 5.0]})
        result = self.compiler.compile("ts_mean(close, 3)", self.fields).evaluate({"close": panel})
        self.assertTrue(result.iloc[:2].isna().all().all())
        self.assertEqual(result.iloc[2, 0], 2.0)
        result = self.compiler.compile("close / 0", self.fields).evaluate({"close": panel})
        self.assertTrue(result.isna().all().all())

    def test_context_and_forward_label_fields_are_prohibited(self):
        fields = {**self.fields, "target": {"factor_usage": "eligible", "semantic_role": "numeric_unknown"},
                  "DATE": {"factor_usage": "context_only", "semantic_role": "observation_time"}}
        for expression in ("target", "DATE"):
            with self.assertRaises(ValueError):
                self.compiler.compile(expression, fields)


class ResearchFixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shared = tempfile.TemporaryDirectory()
        root = Path(cls.shared.name)
        data = root / "data"
        data.mkdir()
        rows = []
        dates = pd.bdate_range("2019-01-01", periods=220)
        for asset in range(4):
            for day, date in enumerate(dates):
                close = (20 + asset * 10) * np.exp(0.001 * day + 0.03 * np.sin(day / (4 + asset)))
                opn = close * (1 + 0.004 * np.sin(day * 0.8 + asset))
                rows.append({"DATE": date.strftime("%Y%m%d"), "TICKER": f"A{asset}", "Adj_Open": opn,
                    "Adj_High": max(opn, close) * (1.01 + 0.002 * np.sin(day / 7)), "Adj_Low": min(opn, close) * 0.99,
                    "Adj_Close": close, "Adj_Volume": 10000 + 1000 * np.sin(day / (3 + asset)) + day,
                    "Adj_MktCap": close * (asset + 1) * 1000000})
        rows.append({"DATE": "20210101", "TICKER": "A0", "Adj_Open": 999999, "Adj_High": 999999,
                     "Adj_Low": 999999, "Adj_Close": 999999, "Adj_Volume": 999999, "Adj_MktCap": 999999})
        pd.DataFrame(rows).to_csv(data / "prices.csv", index=False)
        config = Config.from_dict({"data_root": str(data), "output_root": str(root / "agent1"), "research_end": "2020-06-30", "plots": False})
        ctx = RunContext(config, discover(config), create_run_dir(config))
        EDAAgent(ctx).run()
        assert publish(ctx)["status"] == "completed"
        cls.agent1_root = ctx.run_dir

    @classmethod
    def tearDownClass(cls):
        cls.shared.cleanup()

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.common = {"agent1_run": str(self.agent1_root), "operator_file": str(PROJECT_ROOT / "ts_operators.md"),
                       "memory_db": str(self.root / "memory.sqlite3")}

    def tearDown(self):
        self.temporary.cleanup()

    def ideas(self, count=4):
        config = IdeaConfig.from_dict({**self.common, "output_root": str(self.root / "agent2"), "min_ideas": 1, "max_ideas": count})
        agent = IdeaAgent(config)
        result = agent.run()
        self.assertEqual(result["status"], "completed", result["errors"])
        return agent, result

    def expression_config(self, idea_agent, **extra):
        return ExpressionConfig.from_dict({**self.common, "output_root": str(self.root / "agent3"), "agent2_run": str(idea_agent.artifacts.root),
            "min_validation_points": 20, "preview_rows": 100, **extra})


class PipelineTests(ResearchFixture):
    def test_hypotheses_keep_evidence_and_unknown_field_constraints(self):
        agent, result = self.ideas()
        self.assertEqual(len(result["ideas"]), 4)
        self.assertGreaterEqual(len({idea["family"] for idea in result["ideas"]}), 4)
        for idea in result["ideas"]:
            self.assertEqual(idea["status"], "needs_metadata")
            agent.bundle.validate_evidence(idea["evidence_ids"], idea["dataset_id"])
            self.assertEqual(idea["prediction_status"], "untested_hypothesis_not_measured_alpha")

    def test_repeat_runs_identify_reuse_instead_of_claiming_new_discovery(self):
        self.ideas(1)
        _, result = self.ideas(1)
        self.assertEqual(result["ideas"][0]["novelty_status"], "historical_design_reused")

    def test_agent3_constructs_research_previews_without_approving_fields(self):
        idea_agent, ideas = self.ideas()
        agent = ExpressionAgent(self.expression_config(idea_agent))
        result = agent.run()
        self.assertEqual(result["status"], "completed", result["errors"])
        self.assertEqual({candidate["idea_id"] for candidate in result["expressions"]}, {idea["idea_id"] for idea in ideas["ideas"]})
        for candidate in result["expressions"]:
            self.assertFalse(candidate["ready_for_agent4_factor_evaluation"])
            self.assertTrue(candidate["field_blockers"])
            self.assertLessEqual(candidate["numerical_validation"]["scope"]["date_max"][:10], "2020-06-30")
        self.assertEqual(read_json(agent.artifacts.root / "next_agent_payload.json")["ready_expressions"], [])

    def test_factor_lag_is_applied_after_raw_computation(self):
        idea_agent, _ = self.ideas(1)
        config = self.expression_config(idea_agent)
        registry = OperatorRegistry(config.operator_file)
        bundle = EDABundle(config.agent1_run)
        dataset_id = next(iter(bundle.datasets))
        compiled = ExpressionCompiler(registry, config).compile("ts_returns(Adj_Close, 5)", bundle.fields[dataset_id])
        validator = FactorValidator(bundle, registry, config)
        validation, result = validator.evaluate(compiled, dataset_id)
        prices = validator.load(dataset_id)["panels"]["Adj_Close"]
        expected = ((prices - prices.shift(5)) / prices.shift(5)).shift(1)
        pd.testing.assert_frame_equal(result, expected)
        self.assertTrue(result.iloc[:6].isna().all().all())

    def test_attempts_include_failed_syntax_and_do_not_consume_accepted_quota(self):
        idea_agent, ideas = self.ideas(1)
        agent = ExpressionAgent(self.expression_config(idea_agent))
        identity = ideas["ideas"][0]["idea_id"]
        base = {"idea_id": identity, "construction_rationale": "Test hypothesis implementation", "alignment_explanation": "Negative recent return expresses reversal."}
        failed = agent.construct({**base, "expression": "__import__('os')"})
        accepted = agent.construct({**base, "expression": "-ts_returns(Adj_Close, 5)"})
        self.assertFalse(failed["accepted"])
        self.assertTrue(accepted["accepted"])
        self.assertEqual(len(agent.attempts), 2)
        snapshot = agent.memory.snapshot(agent.bundle.research_end, "2099-01-01T00:00:00Z")
        self.assertTrue(any(record["kind"] == "attempt" and record["outcome"] == "implementation_error" for record in snapshot.records))
        agent.memory.close()

    def test_an_expression_cannot_ignore_a_required_field(self):
        idea_agent, ideas = self.ideas(4)
        agent = ExpressionAgent(self.expression_config(idea_agent))
        idea = next(item for item in ideas["ideas"] if item["family"] == "volume_price_confirmation")
        result = agent.construct({"idea_id": idea["idea_id"], "expression": "ts_returns(Adj_Close, 5)", "construction_rationale": "test", "alignment_explanation": "test"})
        self.assertFalse(result["accepted"])
        self.assertIn("Every required", result["reason"])
        agent.memory.close()

    def test_generated_script_replays_identical_numerical_results(self):
        idea_agent, _ = self.ideas(1)
        agent = ExpressionAgent(self.expression_config(idea_agent))
        result = agent.run()
        candidate = result["expressions"][0]
        path = agent.artifacts.root / "validation" / (candidate["expression_id"] + ".json")
        before = sha256_file(path)
        subprocess.run([sys.executable, str(agent.artifacts.root / candidate["replay_script"])], check=True, capture_output=True)
        self.assertEqual(before, sha256_file(path))

    def test_nonpositive_execution_lag_is_rejected(self):
        with self.assertRaises(ValueError):
            ExpressionConfig.from_dict({"execution_lag": 0})

    def test_unknown_idea_family_is_explicitly_deferred(self):
        idea_agent, _ = self.ideas(1)
        data = read_json(idea_agent.artifacts.root / "ideas.json")
        data["ideas"][0]["family"] = "custom_unsupported_family"
        dump_json(idea_agent.artifacts.root / "ideas.json", data)
        agent = ExpressionAgent(self.expression_config(idea_agent))
        result = agent.run()
        self.assertEqual(result["status"], "completed")
        self.assertEqual(len(result["idea_dispositions"]), 1)
        self.assertEqual(result["expressions"], [])

    def test_offline_templates_do_not_silently_reverse_hypothesis_direction(self):
        idea_agent, _ = self.ideas(1)
        data = read_json(idea_agent.artifacts.root / "ideas.json")
        data["ideas"][0]["expected_return_direction"] = "positive"
        dump_json(idea_agent.artifacts.root / "ideas.json", data)
        agent = ExpressionAgent(self.expression_config(idea_agent))
        result = agent.run()
        self.assertEqual(result["expressions"], [])
        self.assertEqual(len(result["idea_dispositions"]), 1)
        self.assertIn("direction contradicts", result["idea_dispositions"][0]["reason"])

    def test_strict_metadata_mode_defers_unapproved_computation(self):
        idea_agent, _ = self.ideas(1)
        agent = ExpressionAgent(self.expression_config(idea_agent, allow_unapproved_dry_run=False))
        result = agent.run()
        self.assertEqual(result["expressions"], [])
        self.assertEqual(len(result["idea_dispositions"]), 1)


def model_response(turn, calls):
    return {"message": {"role": "assistant", "content": None, "tool_calls": [
        {"id": f"call_{turn}_{index}", "type": "function", "function": {"name": name, "arguments": json.dumps(arguments, ensure_ascii=False)}}
        for index, (name, arguments) in enumerate(calls)]}, "usage": {"total_tokens": 100}, "usage_reported": True}


class ModelLoopTests(ResearchFixture):
    def test_twenty_validated_ideas_survive_turn_limit_and_all_reach_agent3(self):
        _, prior = self.ideas(1)
        template = {key: prior["ideas"][0][key] for key in IDEA_PROPERTIES}
        testament = self

        class Ideas:
            def complete(self, messages, tools):
                budget = json.loads(messages[1]["content"])["remaining_budget"]
                testament.assertEqual(budget["turns"], 1)
                calls = []
                for index in range(21):
                    proposal = {**template, "title": f"Distinct research design {index + 2}",
                                "family": f"fixture_reversal_{index + 2}", "lookback_hint_days": [index + 2]}
                    calls.append(("submit_idea", proposal))
                return model_response(1, calls)

        config = IdeaConfig.from_dict({**self.common, "output_root": str(self.root / "agent2"),
                                       "mode": "llm", "min_ideas": 1, "max_turns": 1, "max_ideas": 20})
        idea_agent = IdeaAgent(config, Ideas())
        ideas = idea_agent.run()
        self.assertEqual((ideas["status"], ideas["llm_status"]), ("completed", "completed_at_turn_budget"))
        self.assertEqual(len(ideas["ideas"]), 20)
        self.assertIn("Idea count/diversity budget exceeded", (idea_agent.artifacts.root / "events.jsonl").read_text(encoding="utf-8"))

        sizes = []

        class Expressions:
            def complete(self, messages, tools):
                batch = json.loads(messages[1]["content"])["ideas"]
                sizes.append(len(batch))
                actions = [("construct_expression", {"idea_id": idea["idea_id"],
                           "expression": f"-ts_returns(Adj_Close, {idea['lookback_hint_days'][0]})",
                           "construction_rationale": "Test a reversal window.", "alignment_explanation": "Prefer weak recent performers."})
                           for idea in batch]
                actions.append(("finish_expressions", {"recommended_followups": []}))
                return model_response(len(sizes), actions)

        agent = ExpressionAgent(self.expression_config(idea_agent, mode="llm"), Expressions())
        result = agent.run()
        self.assertEqual(result["status"], "completed", result["errors"])
        self.assertEqual(sizes, [6, 6, 6, 2])
        self.assertEqual(len(result["expressions"]), 20)
        self.assertEqual(result["unhandled_idea_ids"], [])

    def test_agent2_repairs_fabricated_evidence_and_finishes(self):
        config = IdeaConfig.from_dict({**self.common, "output_root": str(self.root / "agent2"), "mode": "llm", "min_ideas": 1, "max_ideas": 1})
        class FakeClient:
            turn = 0
            agent = None
            def complete(client, messages, tools):
                client.turn += 1
                if client.turn == 3:
                    return model_response(client.turn, [("finish_ideas", {"recommended_followups": ["Confirm field availability."]})])
                agent = client.agent
                dataset_id = next(iter(agent.bundle.datasets))
                proposal = {"title": "Custom short reversal", "family": "custom_reversal", "dataset_id": dataset_id,
                    "mechanism": "Temporary pressure could revert.", "signal_concept": "Recent price increase", "required_fields": ["Adj_Close"],
                    "expected_return_direction": "negative", "forecast_horizon_days": 5, "lookback_hint_days": [5],
                    "applicability": ["Stable security identifiers"], "failure_modes": ["Persistent trends"],
                    "evidence_ids": ["fabricated"] if client.turn == 1 else agent.bundle.field_evidence(dataset_id, ["Adj_Close"]),
                    "history_record_ids": [], "novelty_rationale": "An untested custom hypothesis.", "required_operators": ["ts_returns"]}
                return model_response(client.turn, [("submit_idea", proposal)])
        client = FakeClient()
        agent = IdeaAgent(config, client)
        client.agent = agent
        result = agent.run()
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["llm_status"], "completed")
        self.assertEqual(len(result["ideas"]), 1)
        self.assertIn("Evidence must exist", (agent.artifacts.root / "events.jsonl").read_text(encoding="utf-8"))

    def test_agent2_compacts_tool_history_and_retains_accepted_ideas(self):
        _, prior = self.ideas(1)
        idea = prior["ideas"][0]
        dataset_id = idea["dataset_id"]
        responses = iter([
            model_response(1, [("submit_idea", {key: idea[key] for key in IDEA_PROPERTIES}),
                               ("inspect_dataset", {"dataset_id": dataset_id})]),
            model_response(2, [("read_evidence", {"evidence_ids": idea["evidence_ids"]})]),
            model_response(3, [("finish_ideas", {"recommended_followups": []})]),
        ])
        requests = []

        class FixtureClient:
            def complete(self, messages, tools):
                requests.append(messages)
                return next(responses)

        config = IdeaConfig.from_dict({**self.common, "mode": "llm", "min_ideas": 1, "max_ideas": 1,
                                       "output_root": str(self.root / "agent2")})
        agent = IdeaAgent(config, FixtureClient(), brief={"objective": "Test research goal"})
        agent.bundle.datasets[dataset_id]["fields"][0]["numeric_profile"] = {"large_sample": "x" * 100_000}
        with patch("agent2.agent.MODEL_CONTEXT_TARGET_BYTES", 1):
            result = agent.run()
        self.assertEqual(result["status"], "completed", result["errors"])
        inspection = json.loads(requests[1][-1]["content"])["result"]
        self.assertNotIn("large_sample", requests[1][-1]["content"])
        self.assertIn("point_in_time_verified", inspection["field_columns"])
        expected_ids = {item["evidence_id"] for item in agent.bundle.evidence.values() if item["dataset_id"] == dataset_id}
        self.assertEqual({row[0] for row in inspection["evidence_index"]}, expected_ids)
        self.assertEqual([message["role"] for message in requests[2]], ["system", "user", "assistant", "tool"])
        self.assertEqual(requests[2][2]["tool_calls"][0]["id"], requests[2][3]["tool_call_id"])
        context = json.loads(requests[2][1]["content"])
        self.assertEqual(context["research_brief"]["objective"], "Test research goal")
        self.assertEqual(context["progress"]["accepted_ideas"][0]["idea_id"], idea["idea_id"])

    def test_refinement_keeps_the_parent_family_when_a_prior_variant_entered_the_library(self):
        _, original = self.ideas(1)
        idea = original["ideas"][0]
        parent = {"expression_id": "expr_parent", "expression": "-ts_returns(Adj_Close, 5)",
                  "dataset_id": idea["dataset_id"], "family": idea["family"], "signal_concept": idea["signal_concept"],
                  "idea": {key: idea[key] for key in IDEA_PROPERTIES}}
        config = IdeaConfig.from_dict({**self.common, "curated_memory": True, "min_ideas": 1, "max_ideas": 1,
                                       "output_root": str(self.root / "agent2")})
        brief = {"phase": "refine", "refinement_targets": [parent], "prior_round": 1}
        first = IdeaAgent(config, brief=brief).run()
        self.assertEqual(first["status"], "completed")
        variant, = first["ideas"]
        with FactorLibrary(config.memory_db) as library:
            library.add([make_card({"title": variant["title"], "description": variant["mechanism"],
                                    "family": variant["family"], "dataset_id": variant["dataset_id"]}, "project",
                                   source={"idea_fingerprint": variant["fingerprint"]})])
        second = IdeaAgent(config, brief={**brief, "prior_round": 2,
                                         "explored_fingerprints": [variant["fingerprint"]]}).run()
        self.assertEqual(second["status"], "completed")
        next_idea, = second["ideas"]
        self.assertEqual(next_idea["parent"]["expression_id"], "expr_parent")
        self.assertEqual(next_idea["family"], variant["family"])
        self.assertNotEqual(next_idea["fingerprint"], variant["fingerprint"])

    def test_agent3_repairs_invalid_formula_then_finalizes(self):
        idea_agent, ideas = self.ideas(1)
        config = self.expression_config(idea_agent, mode="llm")
        idea = ideas["ideas"][0]
        identity = idea["idea_id"]
        testcase = self
        class FakeClient:
            turn = 0
            def complete(client, messages, tools):
                client.turn += 1
                testcase.assertEqual([item["function"]["name"] for item in tools],
                                     ["construct_expression", "defer_idea", "finish_expressions"])
                if client.turn == 1:
                    context = json.loads(messages[1]["content"])
                    testcase.assertIn("Adj_Close", context["field_contracts"][idea["dataset_id"]])
                    testcase.assertTrue(set(idea["evidence_ids"]) <= context["evidence_index"].keys())
                    testcase.assertTrue(context["ideas"][0]["reference_ids"])
                if client.turn == 2:
                    testcase.assertIn(identity, json.loads(messages[1]["content"])["progress"]["latest_rejections"])
                if client.turn == 3:
                    return model_response(client.turn, [("finish_expressions", {"recommended_followups": ["Resolve metadata before evaluation."]})])
                expression = "ts_returns(Adj_Close, -5)" if client.turn == 1 else "-ts_returns(Adj_Close, 5)"
                return model_response(client.turn, [("construct_expression", {"idea_id": identity, "expression": expression,
                    "construction_rationale": "Implement short reversal.", "alignment_explanation": "Negative recent return gives higher scores to weaker recent performers."})])
        agent = ExpressionAgent(config, FakeClient())
        result = agent.run()
        self.assertEqual(result["status"], "completed", result["errors"])
        self.assertEqual(result["llm_status"], "completed")
        self.assertEqual(len(agent.attempts), 2)
        self.assertEqual(len(result["expressions"]), 1)
        self.assertEqual(result["expressions"][0]["alignment_status"], "llm_explained_not_independently_proven")

    def test_agent3_hands_off_validated_expressions_at_the_tool_limit(self):
        idea_agent, ideas = self.ideas(2)
        identity, pending = [item["idea_id"] for item in ideas["ideas"]]
        calls = []

        class Model:
            def complete(self, messages, tools):
                calls.append(1)
                return model_response(1, [("construct_expression", {"idea_id": identity, "expression": "-ts_returns(Adj_Close, 5)",
                    "construction_rationale": "Implement reversal.", "alignment_explanation": "Prefer weaker recent performers."})])

        config = self.expression_config(idea_agent, mode="llm", max_tool_calls=1, max_turns=1)
        agent = ExpressionAgent(config, Model())
        result = agent.run()
        self.assertEqual(len(calls), 1)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["llm_status"], "completed_at_tool_budget")
        self.assertEqual(result["unhandled_idea_ids"], [])
        self.assertEqual([item["idea_id"] for item in result["idea_dispositions"]], [pending])
        handoff = read_json(agent.artifacts.root / "next_agent_payload.json")
        self.assertEqual(len(handoff["expressions"]), 1)
        self.assertTrue(handoff["expressions"][0]["numerical_validation"]["passed"])
        self.assertIn("expression_budget_finalized", (agent.artifacts.root / "events.jsonl").read_text(encoding="utf-8"))

    def test_agent3_exhaustion_without_valid_expressions_is_reported_as_failure(self):
        idea_agent, ideas = self.ideas(1)
        identity = ideas["ideas"][0]["idea_id"]

        class Model:
            def complete(self, messages, tools):
                return model_response(1, [("inspect_idea", {"idea_id": identity})])

        config = self.expression_config(idea_agent, mode="llm", max_tool_calls=1)
        result = ExpressionAgent(config, Model()).run()
        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["llm_status"], "tool_budget_exhausted")
        self.assertEqual(result["expressions"], [])
        self.assertIn("尚无通过验证", result["errors"][0])

    def test_budget_exhaustion_is_not_reported_as_completion(self):
        config = IdeaConfig.from_dict({**self.common, "output_root": str(self.root / "agent2"), "mode": "llm", "min_ideas": 1, "max_ideas": 1, "max_turns": 1})
        class EmptyClient:
            def complete(client, messages, tools):
                return {"message": {"role": "assistant", "content": "No structured result."}, "usage": {}}
        agent = IdeaAgent(config, EmptyClient())
        result = agent.run()
        self.assertNotEqual(result["status"], "completed")
        self.assertEqual(result["llm_status"], "turn_budget_exhausted")

    def test_batched_tools_are_processed_in_order(self):
        idea_agent, ideas = self.ideas(1)
        identity = ideas["ideas"][0]["idea_id"]
        class BatchClient:
            def complete(client, messages, tools):
                return model_response(1, [("construct_expression", {"idea_id": identity, "expression": "-ts_returns(Adj_Close, 5)",
                    "construction_rationale": "Implement reversal", "alignment_explanation": "Reverse the sign of recent price increase."}),
                    ("finish_expressions", {"recommended_followups": []})])
        agent = ExpressionAgent(self.expression_config(idea_agent, mode="llm"), BatchClient())
        result = agent.run()
        self.assertEqual(result["status"], "completed")
        self.assertEqual(len(result["expressions"]), 1)


if __name__ == "__main__":
    unittest.main()
