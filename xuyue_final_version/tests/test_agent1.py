"""Behavioral checks for temporal leakage, grouping, contracts, and the agent loop."""

from __future__ import annotations

import dataclasses
import io
import json
import os
import tempfile
import unittest
from collections import deque
from http.client import RemoteDisconnected
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

import numpy as np
import pandas as pd

from agent1.agent import EDAAgent, default_plan, model_context
from agent1.analysis import NumericAccumulator, execute_job, market_metrics
from agent1.core import Config, clean_json, discover, dump_json, load_source, parse_dates, read_json, read_table, sha256_file, source_path, validate_spec
from agent1.llm import ChatClient, ModelConnectionError
from agent1.reporting import build_contract, publish
from agent1.runtime import RunContext, create_run_dir
from research.common import EDABundle


class Fixture(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.data = self.root / "data"
        self.data.mkdir()
        self.config = Config.from_dict({"data_root": str(self.data), "output_root": str(self.root / "out"),
                                       "research_end": "2020-01-03", "plots": False})

    def tearDown(self):
        self.temporary.cleanup()

    def write_market(self, name="prices.csv"):
        path = self.data / name
        path.write_text("DATE,TICKER,Adj_Open,Adj_High,Adj_Low,Adj_Close,Adj_Volume\n"
                        "20200101,A,10,11,9,10,100\n20200102,A,11,12,10,11,120\n"
                        "20200103,A,12,13,11,12,130\n20210101,A,999,1000,998,999,999\n", encoding="utf-8")
        return path

    def context(self):
        manifest = discover(self.config)
        return RunContext(self.config, manifest, create_run_dir(self.config))


class DataBoundaryTests(Fixture):
    def test_numeric_dates_are_calendar_dates(self):
        dates = parse_dates(pd.Series([20200101, "2020-01-02", "bad", 20200230]))
        self.assertEqual(dates.iloc[0], pd.Timestamp("2020-01-01", tz="UTC"))
        self.assertEqual(dates.iloc[1], pd.Timestamp("2020-01-02", tz="UTC"))
        self.assertTrue(dates.iloc[2:].isna().all())

    def test_future_observations_do_not_enter_statistics(self):
        self.write_market()
        dataset = discover(self.config)["datasets"][0]
        frame, info = load_source(self.data, dataset["selected_files"][0], dataset, self.config)
        self.assertEqual(frame["Adj_Close"].max(), 12)
        self.assertEqual(info["rows_after_cutoff"], 1)
        self.assertEqual(info["rows_analyzed"], 3)

    def test_undated_reference_stays_in_audit_and_out_of_historical_research(self):
        self.write_market()
        (self.data / "full_period_members.csv").write_text("ticker,category\nA,old\nFUTURE,late\n", encoding="utf-8")
        ctx = self.context()
        eda = EDAAgent(ctx)
        eda.run()
        reference = next(result for result in ctx.results if result["dataset_id"] not in ctx.research_datasets)
        reference_id = reference["dataset_id"]
        evidence_id = reference["evidence"][0]["evidence_id"]
        self.assertIn(evidence_id, ctx.evidence())
        self.assertNotIn(evidence_id, ctx.evidence(for_research=True))
        with self.assertRaises(ValueError):
            eda.dispatch("inspect_dataset", {"dataset_id": reference_id})
        with self.assertRaises(ValueError):
            eda.dispatch("read_evidence", {"evidence_ids": [evidence_id]})

        publish(ctx)
        bundle = EDABundle(ctx.run_dir)
        self.assertIn(reference_id, bundle.datasets)
        self.assertNotIn(reference_id, bundle.research_datasets)
        self.assertNotIn(evidence_id, bundle.evidence)

    def test_forward_label_values_are_withheld_even_before_cutoff(self):
        path = self.data / "labels.csv"
        path.write_text("DATE,TICKER,signal,fwd_return_5d\n20200101,A,1,987654321\n20200102,A,2,876543210\n", encoding="utf-8")
        ctx = self.context()
        EDAAgent(ctx).run()
        field = next(f for f in ctx.results[0]["fields"] if f["column"] == "fwd_return_5d")
        self.assertTrue(field["analysis_suppressed"])
        self.assertIsNone(field["numeric"])
        self.assertIsNone(field["missing_fraction"])
        self.assertNotIn("987654321", json.dumps(ctx.result_observation(ctx.results[0])))
        self.assertNotIn("987654321", json.dumps(ctx.results[0]["evidence"]))
        contract = build_contract(ctx)
        self.assertEqual(next(f for f in contract["datasets"][0]["fields"] if f["name"] == "fwd_return_5d")["factor_usage"], "prohibited")

    def test_all_interval_starts_respect_cutoff_and_end_is_clipped(self):
        (self.data / "reference.csv").write_text("permno,linkdt,linkenddt,indfrom,indthru\n"
            "100,20190101,20260101,20190101,20260101\n"
            "200,20190101,20260101,20250101,20260101\n", encoding="utf-8")
        dataset = discover(self.config)["datasets"][0]
        frame, info = load_source(self.data, dataset["selected_files"][0], dataset, self.config)
        self.assertEqual(len(frame), 1)
        self.assertEqual(frame.iloc[0]["linkenddt"], "2020-01-03")
        self.assertEqual(info["rows_after_cutoff"], 1)

    def test_changed_source_is_rejected(self):
        path = self.write_market()
        dataset = discover(self.config)["datasets"][0]
        path.write_text(path.read_text() + "20200103,B,1,1,1,1,1\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "changed"):
            load_source(self.data, dataset["selected_files"][0], dataset, self.config)

    def test_content_hash_detects_restored_stat(self):
        path = self.write_market()
        dataset = discover(self.config)["datasets"][0]
        info = {**dataset["selected_files"][0], "sha256": sha256_file(path)}
        stat = path.stat()
        content = path.read_bytes().replace(b",12,130", b",13,130")
        path.write_bytes(content)
        os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns))
        with self.assertRaisesRegex(ValueError, "fingerprint"):
            load_source(self.data, info, dataset, self.config)

    def test_no_cross_asset_return(self):
        frame = pd.DataFrame({"DATE": [20200101, 20200102, 20200101, 20200102], "TICKER": ["A", "A", "B", "B"], "Adj_Close": [10, 11, 1000, 1100]})
        result = market_metrics(frame, {"date_column": "DATE", "entity_column": "TICKER"})
        self.assertEqual(result["valid_adjacent_return_count"], 2)
        self.assertEqual(result["extreme_adjacent_return_count"], 0)

    def test_prefix_limit_is_not_reported_as_full_data(self):
        self.write_market()
        self.config.max_rows_per_file = 2
        ctx = self.context()
        job = {"config": dataclasses.asdict(self.config), "dataset": next(iter(ctx.datasets.values())),
               "analysis_id": "test", "spec": default_plan(next(iter(ctx.datasets.values()))), "output_path": str(ctx.run_dir / "test.json")}
        dump_json(ctx.run_dir / "job.json", job)
        result = execute_job(ctx.run_dir / "job.json")
        self.assertTrue(result["scope"]["limited"])
        self.assertEqual(result["scope"]["rows_analyzed"], 2)

    def test_duplicate_headers_and_nested_json_are_rejected(self):
        path = self.data / "bad.csv"
        path.write_text("x,x\n1,2\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            read_table(path, 10)
        nested = self.data / "nested.json"
        nested.write_text('[{"x": {"a": 1}}]', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Nested"):
            read_table(nested, 10)

    def test_path_escape_and_unknown_analysis_are_rejected(self):
        self.write_market()
        with self.assertRaisesRegex(ValueError, "escapes"):
            source_path(self.data, "../outside.csv")
        dataset = discover(self.config)["datasets"][0]
        spec = default_plan(dataset)
        spec["analyses"] = ["execute_python"]
        with self.assertRaises(ValueError):
            validate_spec(spec, dataset)

    def test_streamed_moments_match_combined_values(self):
        accumulator = NumericAccumulator()
        accumulator.add(pd.Series([1.0, 2.0, np.nan]))
        accumulator.add(pd.Series([3.0, 4.0, np.inf]))
        result = accumulator.result()
        self.assertEqual(result["finite_count"], 4)
        self.assertAlmostEqual(result["mean"], 2.5)
        self.assertAlmostEqual(result["std_population"], float(np.std([1, 2, 3, 4])))
        self.assertEqual(result["infinite_count"], 1)
        self.assertEqual(json.loads(json.dumps(clean_json({"x": np.inf}), allow_nan=False)), {"x": None})


class AgentIntegrationTests(Fixture):
    def test_offline_scripts_reports_and_conservative_contract(self):
        path = self.write_market()
        initial_hash = sha256_file(path)
        ctx = self.context()
        EDAAgent(ctx).run()
        report = publish(ctx)
        errors = "\n".join(path.read_text(encoding="utf-8") for path in (ctx.run_dir / "logs").glob("*.stderr.txt"))
        self.assertEqual(report["status"], "completed", errors)
        self.assertEqual(sha256_file(path), initial_hash)
        self.assertTrue((ctx.run_dir / "scripts" / "eda_001.py").exists())
        for artifact in ("input_manifest.json", "data_contract.json", "eda_results.json", "next_agent_payload.json", "report.html", "report.md", "field_catalog.csv"):
            self.assertTrue((ctx.run_dir / artifact).is_file(), artifact)
        contract = read_json(ctx.run_dir / "data_contract.json")
        close = next(f for f in contract["datasets"][0]["fields"] if f["name"] == "Adj_Close")
        self.assertEqual(close["factor_usage"], "candidate_requires_confirmation")
        self.assertFalse(close["point_in_time_verified"])
        evidence = {e["evidence_id"] for e in report["evidence"]}
        self.assertTrue(all(set(f["evidence_ids"]).issubset(evidence) for f in report["computed_findings"]))
        profile = next(f for f in ctx.results[0]["fields"] if f["column"] == "Adj_Close")
        self.assertEqual(profile["numeric"]["max"], 12)

    def test_reviewed_metadata_is_required_for_approval(self):
        self.write_market()
        self.config.overrides = [{"pattern": "prices.csv", "fields": {"Adj_Close": {
            "description": "Reviewed test fixture", "unit": "USD", "availability": "after_close_next_session_execution",
            "point_in_time_verified": True, "approved_for_factor": True, "adjustment": "test_fixture_no_adjustment"}}}]
        ctx = self.context()
        EDAAgent(ctx).run()
        fields = build_contract(ctx)["datasets"][0]["fields"]
        self.assertEqual(next(f for f in fields if f["name"] == "Adj_Close")["factor_usage"], "eligible")
        self.assertEqual(next(f for f in fields if f["name"] == "DATE")["factor_usage"], "context_only")

    def test_model_selects_script_recovers_bad_tool_and_cites_evidence(self):
        self.write_market()
        self.config.mode = "llm"
        ctx = self.context()
        class FakeClient:
            turn = 0
            def complete(client, messages, tools):
                client.turn += 1
                dataset_id = next(iter(ctx.datasets))
                if client.turn == 1:
                    name, arguments = "execute_shell", {"command": "forbidden"}
                elif client.turn == 2:
                    name, arguments = "run_eda_analysis", {"dataset_id": dataset_id, "analyses": ["market_quality", "time_series"], "columns": ["Adj_Close"], "rationale": "Validate adjacent returns separately by security."}
                else:
                    name, arguments = "finish_eda", {"findings": [{"statement": "The analyzed scope has three observations.", "evidence_ids": [ctx.results[-1]["analysis_id"] + ".scope"], "implication_for_research": "Future rows were excluded; verify source metadata."}], "recommended_followups": ["Confirm availability."]}
                return {"message": {"role": "assistant", "content": None, "tool_calls": [{"id": f"call_{client.turn}", "type": "function", "function": {"name": name, "arguments": json.dumps(arguments)}}]}, "usage": {"total_tokens": 20}, "usage_reported": True}
        EDAAgent(ctx, FakeClient()).run()
        report = publish(ctx)
        self.assertEqual(ctx.llm_status, "completed")
        self.assertEqual(len(ctx.results), 2)
        self.assertEqual(report["status"], "completed")
        self.assertEqual(len(report["model_interpretations"]), 1)
        self.assertIn("Unknown tool", (ctx.run_dir / "events.jsonl").read_text(encoding="utf-8"))

    def test_fabricated_evidence_cannot_finalize(self):
        self.write_market()
        ctx = self.context()
        with self.assertRaisesRegex(ValueError, "existing evidence"):
            EDAAgent(ctx).dispatch("finish_eda", {"findings": [{"statement": "A claim", "evidence_ids": ["invented"], "implication_for_research": "Do something"}], "recommended_followups": []})

    def test_finish_accepts_many_valid_citations(self):
        self.write_market()
        ctx = self.context()
        evidence = {f"eda_001.field_{index}": {} for index in range(17)}
        with patch.object(ctx, "evidence", return_value=evidence):
            result = EDAAgent(ctx).dispatch("finish_eda", {
                "findings": [{"statement": "Several fields require metadata review.",
                              "evidence_ids": list(evidence),
                              "implication_for_research": "Verify field availability."}],
                "recommended_followups": [],
            })
        self.assertEqual(result["accepted_findings"], 1)

    def test_configuration_never_accepts_inline_credentials_or_string_booleans(self):
        with self.assertRaises(ValueError):
            Config.from_dict({"research_end": "2020-01-01", "llm": {"api_key": "must-not-be-written"}})
        with self.assertRaises(ValueError):
            Config.from_dict({"research_end": "2020-01-01", "overrides": [{"pattern": "*", "fields": {"x": {"approved_for_factor": "false"}}}]})

    def test_missing_model_configuration_fails_explicitly(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(ValueError, "requires"):
                ChatClient({})

    def test_unfinished_model_run_has_partial_status(self):
        self.write_market()
        self.config.mode = "llm"
        self.config.max_llm_turns = 1
        ctx = self.context()
        class NeverFinishes:
            def complete(client, messages, tools):
                return {"message": {"role": "assistant", "content": "An unstructured reply is not completion."}, "usage": {}}
        EDAAgent(ctx, NeverFinishes()).run()
        self.assertEqual(ctx.llm_status, "turn_budget_exhausted")
        self.assertEqual(publish(ctx)["status"], "partial")
        verified = publish(ctx, allow_verified_data=True)
        self.assertEqual(verified["status"], "completed")
        self.assertTrue(verified["verified_data_only"])
        ctx.failures.append({"analysis_id": "eda_002", "error": "Data analysis failed"})
        blocked = publish(ctx, allow_verified_data=True)
        self.assertEqual(blocked["status"], "partial")
        self.assertFalse(blocked["verified_data_only"])

    def test_token_usage_does_not_force_an_early_summary(self):
        self.write_market()
        self.config.mode = "llm"
        self.config.max_llm_turns = 3
        self.config.llm = {"max_total_tokens": 15000, "max_output_tokens": 3000}
        ctx = self.context()
        testcase = self

        class Model:
            turn = 0

            def complete(client, messages, tools):
                client.turn += 1
                evidence_id = ctx.results[0]["analysis_id"] + ".scope"
                if client.turn < 3:
                    testcase.assertIn("read_evidence", [tool["function"]["name"] for tool in tools])
                    name, arguments = "read_evidence", {"evidence_ids": [evidence_id]}
                else:
                    testcase.assertEqual([message["role"] for message in messages], ["system", "user"])
                    testcase.assertEqual([tool["function"]["name"] for tool in tools], ["finish_eda"])
                    request = json.loads(messages[-1]["content"])
                    verified = request["calculated_findings"]
                    testcase.assertTrue(any(evidence_id in item["evidence_ids"] for item in verified))
                    name, arguments = "finish_eda", {
                        "findings": [{"statement": "Measured scope recorded.", "evidence_ids": [evidence_id],
                                      "implication_for_research": "Respect the research cutoff."}],
                        "recommended_followups": [],
                    }
                return {"message": {"tool_calls": [{"id": f"call-{client.turn}",
                         "function": {"name": name, "arguments": json.dumps(arguments)}}]},
                        "usage": {"prompt_tokens": 70000, "total_tokens": 71000}}

        EDAAgent(ctx, Model()).run()
        self.assertEqual(publish(ctx)["status"], "completed")
        self.assertEqual(sum(item["total_tokens"] for item in ctx.llm_usage), 213000)

    def test_established_route_404_after_disconnects_switches_to_eda_summary(self):
        self.write_market()
        self.config.mode = "llm"
        ctx = self.context()
        dataset = next(iter(ctx.datasets))
        environment = {"AGENT1_BASE_URL": "https://example.invalid/v1", "AGENT1_API_KEY": "test-secret", "AGENT1_MODEL": "test-model"}
        client = ChatClient({"max_retries": 2}, environment=environment, emit=ctx.log)

        def respond(name, arguments):
            call = {"id": name, "type": "function", "function": {"name": name, "arguments": json.dumps(arguments)}}
            result = {"choices": [{"message": {"role": "assistant", "tool_calls": [call]}}], "usage": {"total_tokens": 20}}
            return io.BytesIO(json.dumps(result).encode())

        plan = respond("run_eda_analysis", {"dataset_id": dataset, "analyses": ["market_quality"],
                                           "columns": ["Adj_Close"], "rationale": "Review the price data."})
        not_found = HTTPError(client.base_url, 404, "Not Found", {}, io.BytesIO())
        summary_args = {"findings": [{"statement": "Checked the analysis scope.",
            "evidence_ids": ["unverified"], "implication_for_research": "Keep the cutoff."}], "recommended_followups": []}
        invalid_summary = respond("finish_eda", summary_args)
        summary_args["findings"][0]["evidence_ids"] = ["eda_002.scope"]
        summary = respond("finish_eda", summary_args)
        responses = [plan, RemoteDisconnected(), RemoteDisconnected(), not_found, invalid_summary, summary]
        with patch("urllib.request.urlopen", side_effect=responses) as requests:
            with patch("agent1.llm.time.sleep"):
                EDAAgent(ctx, client).run()
        self.assertEqual(len(ctx.results), 2)
        self.assertEqual(publish(ctx)["status"], "completed")
        self.assertIn("model_summary_recovery", (ctx.run_dir / "events.jsonl").read_text(encoding="utf-8"))
        payloads = [json.loads(call.args[0].data) for call in requests.call_args_list]
        self.assertEqual(payloads[1], payloads[2])
        self.assertEqual(payloads[2], payloads[3])
        self.assertEqual([item["role"] for item in payloads[4]["messages"]], ["system", "user"])
        self.assertEqual(payloads[4]["tool_choice"]["function"]["name"], "finish_eda")
        self.assertIn("existing evidence IDs", json.loads(payloads[5]["messages"][-1]["content"])["previous_validation_error"])


class TransportTests(unittest.TestCase):
    def test_custom_header_and_tool_call_response(self):
        environment = {"AGENT1_BASE_URL": "https://example.invalid/v1", "AGENT1_API_KEY": "test-secret", "AGENT1_MODEL": "test-model"}
        response = {"choices": [{"message": {"role": "assistant", "content": None, "tool_calls": [
            {"id": "c1", "type": "function", "function": {"name": "inspect_dataset", "arguments": '{"dataset_id":"d1"}'}}]}}], "usage": {"total_tokens": 123}}
        with patch.dict(os.environ, environment), patch("urllib.request.urlopen", return_value=io.BytesIO(json.dumps(response).encode())) as request:
            client = ChatClient({"auth_header": "api-key"})
            result = client.complete([{"role": "user", "content": "Inspect data"}], [])
            sent = request.call_args.args[0]
            self.assertEqual(sent.get_header("Api-key"), "test-secret")
            self.assertEqual(sent.full_url, "https://example.invalid/v1/chat/completions")
            self.assertEqual(json.loads(sent.data)["model"], "test-model")
            self.assertEqual(result["message"]["tool_calls"][0]["id"], "c1")
            self.assertEqual(client.total_tokens, 123)

    def test_http_error_does_not_echo_secrets(self):
        environment = {"AGENT1_BASE_URL": "https://example.invalid/v1", "AGENT1_API_KEY": "test-secret", "AGENT1_MODEL": "test-model"}
        error = HTTPError("https://example.invalid", 401, "test-secret", {}, io.BytesIO(b"test-secret"))
        with patch.dict(os.environ, environment), patch("urllib.request.urlopen", side_effect=error) as request:
            with self.assertRaisesRegex(RuntimeError, "HTTP 401") as raised:
                ChatClient({}).complete([], [])
            self.assertEqual(request.call_count, 1)
            self.assertNotIn("test-secret", str(raised.exception))

    def test_first_404_reports_the_config_route_without_retrying(self):
        environment = {"AGENT1_BASE_URL": "https://example.invalid/v1", "AGENT1_API_KEY": "test-secret", "AGENT1_MODEL": "test-model"}
        error = HTTPError("https://example.invalid/v1/chat/completions", 404, "test-secret", {}, io.BytesIO(b"test-secret"))
        client = ChatClient({}, environment=environment)
        with patch("urllib.request.urlopen", side_effect=error) as request:
            with self.assertRaisesRegex(RuntimeError, "HTTP 404") as raised:
                client.complete([], [])
        self.assertEqual(request.call_count, 1)
        self.assertNotIsInstance(raised.exception, ModelConnectionError)
        self.assertNotIn("test-secret", str(raised.exception))

    def test_404_retries_after_the_same_route_answered(self):
        environment = {"AGENT1_BASE_URL": "https://example.invalid/v1", "AGENT1_API_KEY": "test-secret", "AGENT1_MODEL": "test-model"}
        response = json.dumps({"choices": [{"message": {"content": "ok"}}], "usage": {"total_tokens": 30}}).encode()
        error = HTTPError("https://example.invalid/v1/chat/completions", 404, "Not Found", {}, io.BytesIO())
        events = []
        client = ChatClient({}, environment=environment, emit=lambda event, **payload: events.append((event, payload)))
        with patch("urllib.request.urlopen", side_effect=[io.BytesIO(response), error, io.BytesIO(response)]) as requests:
            with patch("agent1.llm.time.sleep"):
                client.complete([], [])
                client.complete([{"role": "user", "content": "Continue EDA."}], [])
        self.assertEqual(client.total_tokens, 60)
        self.assertEqual(requests.call_args_list[1].args[0].data, requests.call_args_list[2].args[0].data)
        self.assertEqual(events[0][0], "model_retry")
        self.assertIn("HTTP 404", events[0][1]["reason"])

    def test_custom_retry_policy_recovers_after_timeouts_and_404s(self):
        environment = {"AGENT1_BASE_URL": "https://example.invalid/v1", "AGENT1_API_KEY": "test-secret", "AGENT1_MODEL": "test-model"}
        response = json.dumps({"choices": [{"message": {"content": "ok"}}], "usage": {"total_tokens": 30}}).encode()
        failures = [TimeoutError(), TimeoutError(), *[
            HTTPError("https://example.invalid/v1/chat/completions", 404, "Not Found", {}, io.BytesIO())
            for _ in range(2)
        ]]
        events = []
        client = ChatClient({"max_retries": 5, "retry_wait_seconds": 2.5}, environment=environment,
                            emit=lambda event, **payload: events.append((event, payload)))
        with patch("urllib.request.urlopen", side_effect=[io.BytesIO(response), *failures, io.BytesIO(response)]) as requests:
            with patch("agent1.llm.time.sleep") as sleep:
                client.complete([], [])
                result = client.complete([{"role": "user", "content": "Continue generating hypotheses."}], [])
        sent = [request.args[0].data for request in requests.call_args_list]
        self.assertEqual(sent[1:], [sent[1]] * 5)
        self.assertEqual([wait.args for wait in sleep.call_args_list], [(2.5,)] * 4)
        self.assertEqual([event for event, _ in events], ["model_retry"] * 4)
        self.assertEqual([details["retry"] for _, details in events], [1, 2, 3, 4])
        self.assertTrue(all(details["max_retries"] == 5 and details["delay_seconds"] == 2.5 for _, details in events))
        self.assertEqual(result["message"]["content"], "ok")
        self.assertEqual(client.total_tokens, 60)

    def test_retries_a_gateway_disconnect_without_changing_the_model_request(self):
        environment = {"AGENT1_BASE_URL": "https://example.invalid/v1", "AGENT1_API_KEY": "test-secret", "AGENT1_MODEL": "test-model"}
        response = {"choices": [{"message": {"role": "assistant", "content": "finished"}}], "usage": {"total_tokens": 20}}
        events = []
        client = ChatClient({"max_retries": 2}, environment=environment, emit=lambda name, **payload: events.append((name, payload)))
        with patch("urllib.request.urlopen", side_effect=[RemoteDisconnected("test-secret"), io.BytesIO(json.dumps(response).encode())]) as request:
            with patch("agent1.llm.time.sleep") as sleep:
                result = client.complete([{"role": "user", "content": "Finish EDA."}], [])
        self.assertEqual(request.call_count, 2)
        self.assertEqual(request.call_args_list[0].args[0].data, request.call_args_list[1].args[0].data)
        sleep.assert_called_once_with(1)
        self.assertEqual(events[0][0], "model_retry")
        self.assertEqual(events[0][1]["retry"], 1)
        self.assertNotIn("test-secret", str(events))
        self.assertEqual(result["message"]["content"], "finished")
        self.assertEqual(client.total_tokens, 20)

    def test_persistent_gateway_disconnect_is_bounded_and_reports_safe_status(self):
        environment = {"AGENT1_BASE_URL": "https://example.invalid/v1", "AGENT1_API_KEY": "test-secret", "AGENT1_MODEL": "test-model"}
        client = ChatClient({"max_retries": 2}, environment=environment)
        with patch("urllib.request.urlopen", side_effect=RemoteDisconnected("test-secret")) as request:
            with patch("agent1.llm.time.sleep"):
                with self.assertRaisesRegex(ModelConnectionError, "3") as raised:
                    client.complete([], [])
        self.assertEqual(request.call_count, 3)
        self.assertNotIn("test-secret", str(raised.exception))
        self.assertEqual(client.total_tokens, 0)

    def test_context_compaction_keeps_whole_tool_exchanges(self):
        base = [{"role": "system", "content": "EDA"}, {"role": "user", "content": "Latest verified profiles"}]
        older = [{"role": "assistant", "tool_calls": [{"id": "old"}]},
                 {"role": "tool", "tool_call_id": "old", "content": "x" * 31000}]
        latest = [{"role": "assistant", "tool_calls": [{"id": "new"}]},
                  {"role": "tool", "tool_call_id": "new", "content": "y" * 3000}]
        self.assertEqual(model_context(base, deque([(older, 31200), (latest, 3200)])), base + latest)


if __name__ == "__main__":
    unittest.main()
