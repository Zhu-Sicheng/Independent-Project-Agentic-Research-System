import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

from agent5.feedback import write_feedback
from agent6.pipeline import refinement_targets
from agent7.report import extract_chunk, import_report
from research.library import FactorLibrary, make_card
from research.memory import ResearchMemory


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.db = Path(directory.name) / "research.db"

    def test_similar_cards_replace_only_on_comparable_improvement(self):
        def card(formula, sharpe, end="2020-12-31"):
            return make_card({
                "title": "Relative volume", "description": "Volume relative to recent activity.",
                "family": "relative_volume", "expression": formula,
                "scope": {"universe": "US equities", "start": "2015-01-01", "end": end, "evaluation": "long_short"},
                "metrics": [{"name": "Sharpe", "value": sharpe}],
            }, "report", source={"published_on": end})

        with FactorLibrary(self.db) as library:
            library.add([card("volume / ts_mean(volume, 20)", 0.7)])
            result, = library.add([card("volume / ts_mean(volume, 25)", 0.9)])
            self.assertEqual(result["status"], "replaced")
            result, = library.add([card("volume / ts_mean(volume, 30)", 1.2, "2021-12-31")])
            self.assertEqual(result["status"], "kept_existing")
            result, = library.add([card("volume / ts_mean(volume, 30)", 0.8)])
            self.assertEqual(result["status"], "kept_existing")
            retained, = library.page("report")["cards"]
            self.assertEqual(retained["metrics"][0]["value"], 0.9)
            self.assertEqual(len(library.snapshot("2020-12-31", "2099-01-01T00:00:00Z").search()), 1)

    def test_external_knowledge_requires_availability_and_measurement_by_research_cutoff(self):
        data = {"title": "Factor", "description": "Auditable study", "scope": {"end": "2019-12-31"}}
        with FactorLibrary(self.db) as library:
            for title, published, end in (
                ("Available at cutoff", "2020-12-31", "2020-12-31"),
                ("Published afterward", "2021-01-01", "2019-12-31"),
                ("No publication date", "", "2019-12-31"),
                ("No measurement end", "2019-12-31", ""),
                ("Measurement afterward", "2020-01-01", "2021-01-01"),
            ):
                library.add([make_card({**data, "title": title, "scope": {"end": end}}, "report",
                                       source={"published_on": published})])
            self.assertEqual(library.page("report")["counts"]["report"], 5)
            seen = library.snapshot("2020-12-31", "2099-01-01T00:00:00Z").search()
            self.assertEqual([item["payload"]["title"] for item in seen], ["Available at cutoff"])

    def test_report_retries_missing_tools_and_invalid_evidence_pages(self):
        class Model:
            calls = 0
            def complete(self, messages, tools, *, tool_choice):
                self.calls += 1
                if self.calls == 1:
                    return {"message": {"content": "Free text"}}
                page = 99 if self.calls == 2 else 1
                batch = {"factors": [{"title": "Known factor", "description": "Verified evidence page.", "pages": [page]}]}
                return {"message": {"tool_calls": [{"function": {"name": "extract_factors", "arguments": json.dumps(batch)}}]}}

        model = Model()
        result = extract_chunk(model, [{"page": 1, "text": "Factor evidence"}])
        self.assertEqual(model.calls, 3)
        self.assertEqual(result["cards"][0]["source"]["pages"], [1])

    def test_old_feedback_migrates_once_and_deleted_card_stays_deleted(self):
        memory = ResearchMemory(self.db)
        try:
            memory.append(kind="feedback", run_id="legacy", logical_id="legacy", dataset_id="ds_1",
                          family="trend", data_end="2020-12-31", split="development", outcome="inconclusive",
                          payload={"verification": "ours_in_sample_backtest_and_stability", "expression": "close",
                                   "metrics": {"sharpe": 0.6}, "reviewer": {"decision": "optimize"}})
        finally:
            memory.close()
        with FactorLibrary(self.db) as library:
            card, = library.page("project")["cards"]
            self.assertTrue(library.remove(card["card_id"]))
        with FactorLibrary(self.db) as library:
            self.assertEqual(library.page("project")["cards"], [])
            self.assertEqual(library.connection.execute("SELECT count(*) FROM records").fetchone()[0], 1)

    def test_project_feedback_selects_promising_frozen_formulas(self):
        def record(identity, score, family, coverage=1):
            return {
                "expression_id": identity, "idea_id": identity, "round": 1, "status": "evaluated",
                "expression": "-ts_returns(close, 5)", "selected_expression": f"ts_mean(close, {len(identity)})",
                "dataset_id": "ds_1", "family": family, "portfolio": "cross_sectional",
                "sample_start": "2015-01-01", "decision": "optimize",
                "is": {"metrics": {"sharpe": score, "active_days": 100, "held_return_coverage": coverage}, "config": {},
                       "settings": {"cost_bps": 5}},
                "display": {"segments": {"oos": {"sharpe": 9999}}},
            }

        rows = [record("weak", -0.8, "reversal"), record("valid", 0.2, "trend"),
                record("greatest", 0.7, "quality"), record("thin", 0.9, "reversal", coverage=0.5)]
        ideas = {row["idea_id"]: {"title": row["family"], "mechanism": "Tested premise", "signal_concept": "test",
                                  "required_fields": ["close"], "forecast_horizon_days": 5}
                 for row in rows}
        with patch("research.library.PROJECT_LIMIT", 1):
            self.assertEqual(write_feedback(self.db, rows, "run", "2020-12-31", ideas=ideas), 1)
        with FactorLibrary(self.db) as library:
            retained, = library.page("project")["cards"]
        self.assertEqual(retained["expression"], rows[2]["selected_expression"])
        self.assertNotIn("9999", json.dumps(retained))
        parents = refinement_targets(rows, ideas, 2)
        self.assertEqual([p["expression_id"] for p in parents], ["greatest", "valid"])
        self.assertEqual(parents[0]["expression"], rows[2]["selected_expression"])

    def test_pdf_import_cites_pages_preserves_metrics_and_is_idempotent(self):
        writer = PdfWriter()
        page = writer.add_blank_page(300, 300)
        stream = DecodedStreamObject()
        stream.set_data(b"BT /F1 12 Tf 10 100 Td (Volume pressure. Sharpe 0.8. Rank IC 0.03.) Tj ET")
        page[NameObject("/Contents")] = stream
        page[NameObject("/Resources")] = DictionaryObject({
            NameObject("/Font"): DictionaryObject({
                NameObject("/F1"): DictionaryObject({NameObject("/Type"): NameObject("/Font"),
                                                      NameObject("/Subtype"): NameObject("/Type1"),
                                                      NameObject("/BaseFont"): NameObject("/Helvetica")})
            })
        })
        pdf = io.BytesIO()
        writer.write(pdf)
        testcase = self

        class Model:
            def complete(self, messages, tools, *, tool_choice):
                testcase.assertIn("Volume pressure", messages[-1]["content"])
                factor = {"title": "Volume pressure", "family": "volume", "description": "A report premise.",
                          "expression": "volume / ts_mean(volume, 20)", "pages": [1], "scope": {},
                          "metrics": [{"name": "Sharpe", "value": 0.8, "page": 1}, {"name": "Rank IC", "value": 0.03, "page": 1}]}
                args = json.dumps({"factors": [factor], "report_title": "Fixture", "published_on": ""})
                return {"message": {"tool_calls": [{"function": {"name": "extract_factors", "arguments": args}}]}}

        first = import_report(pdf.getvalue(), "example.pdf", Model(), self.db)
        second = import_report(pdf.getvalue(), "example.pdf", Model(), self.db)
        self.assertEqual(first["results"][0]["status"], "added")
        self.assertEqual(second["results"][0]["status"], "kept_existing")
        with FactorLibrary(self.db) as library:
            card, = library.page("report")["cards"]
        self.assertEqual(card["source"]["pages"], [1])
        self.assertEqual(len(card["metrics"]), 2)
