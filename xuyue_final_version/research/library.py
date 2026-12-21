"""Curated project and report factors stored in the local research database."""

from __future__ import annotations

import datetime as dt
import difflib
import json
import math
import re
import sqlite3
import unicodedata
from pathlib import Path

from agent1.core import clean_json
from .common import digest, now_utc, text, timestamp
from .memory import MemorySnapshot

ORIGINS = {"project", "report"}
PROJECT_LIMIT = 60
PROJECT_METRICS = ("sharpe", "rank_ic", "ann_return", "max_drawdown", "turnover", "pearson_ic")


def finite(value):
    return type(value) in (int, float) and -math.inf < value < math.inf


def normalized(value):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value or "").casefold()).replace("−", "-")


def eligible_metrics(metrics, decision):
    sharpe, ic = metrics.get("sharpe"), metrics.get("rank_ic")
    return (decision in {"accept", "optimize"} and finite(sharpe)
            and (sharpe > 0 or (sharpe >= -0.1 and finite(ic) and ic >= 0.005)))


def promising(record):
    metrics = (record.get("is") or {}).get("metrics") or {}
    days, coverage = metrics.get("active_days"), metrics.get("held_return_coverage")
    return (record.get("status") == "evaluated" and finite(days) and days >= 60
            and finite(coverage) and coverage >= 0.8
            and eligible_metrics(metrics, record.get("decision")))


def project_rank(record):
    metrics = record["is"]["metrics"]
    flags = (record.get("stability_is") or {}).get("flags") or []
    ic = metrics.get("rank_ic")
    return (record.get("decision") == "accept", not flags, metrics["sharpe"], ic if finite(ic) else 0)


def _optional(value, name, limit):
    if value is None or (isinstance(value, str) and not value.strip()):
        return ""
    return text(value, name, limit)


def _date(value, name):
    value = _optional(value, name, 10)
    if value and dt.date.fromisoformat(value).isoformat() != value:
        raise ValueError(f"{name} 须采用 YYYY-MM-DD 格式。")
    return value


def make_card(data, origin, *, source=None, manual=False):
    """Validate a card at the boundary before comparing or storing it."""
    if origin not in ORIGINS or not isinstance(data, dict):
        raise ValueError("请选择项目因子或研报因子，并填写有效的因子卡。")
    scope = data.get("scope") or {}
    if not isinstance(scope, dict):
        raise ValueError("指标口径须为对象。")
    scope = {
        "universe": _optional(scope.get("universe"), "股票池", 300),
        "start": _date(scope.get("start"), "样本起点"),
        "end": _date(scope.get("end"), "样本终点"),
        "evaluation": _optional(scope.get("evaluation"), "评价划分", 200),
        "holding_days": scope.get("holding_days"),
        "cost_bps": scope.get("cost_bps"),
    }
    if scope["start"] and scope["end"] and scope["start"] > scope["end"]:
        raise ValueError("样本起点须早于或等于终点。")
    if scope["holding_days"] is not None and (type(scope["holding_days"]) is not int or scope["holding_days"] < 1):
        raise ValueError("持有期须为正整数交易日。")
    if scope["cost_bps"] is not None and (not finite(scope["cost_bps"]) or scope["cost_bps"] < 0):
        raise ValueError("成本须为非负数值。")
    metrics = data.get("metrics", [])
    if not isinstance(metrics, list) or len(metrics) > 80:
        raise ValueError("指标须为数组，每张卡最多 80 项。")
    checked = []
    for item in metrics:
        if not isinstance(item, dict) or not finite(item.get("value")):
            raise ValueError("每项指标需要有效的名称和数值。")
        metric = {"name": text(item.get("name"), "指标名", 100), "value": item["value"],
                  "unit": _optional(item.get("unit"), "指标单位", 30),
                  "scope": _optional(item.get("scope"), "指标口径", 300)}
        if type(item.get("page")) is int and item["page"] > 0:
            metric["page"] = item["page"]
        if metric not in checked:
            checked.append(metric)
    source = dict(source or {})
    if "published_on" in source:
        source["published_on"] = _date(source["published_on"], "来源可得日期")
    return {"origin": origin, "title": text(data.get("title"), "因子名称", 240),
            "family": _optional(data.get("family"), "机制族", 100),
            "description": text(data.get("description"), "因子说明", 5000),
            "expression": _optional(data.get("expression"), "因子表达式", 4000),
            "dataset_id": _optional(data.get("dataset_id"), "数据集", 240),
            "scope": scope, "metrics": checked, "source": source, "manual": manual}


def similar(left, right):
    if left["dataset_id"] and right["dataset_id"] and left["dataset_id"] != right["dataset_id"]:
        return False
    expr, peer = normalized(left["expression"]), normalized(right["expression"])
    if expr and peer and expr == peer:
        return True
    family = normalized(left["family"])
    same_family = bool(family) and family == normalized(right["family"])
    title, name = normalized(left["title"]), normalized(right["title"])
    if title == name and (same_family or not expr or not peer):
        return True
    if not same_family:
        return False
    if expr and peer:
        pattern = r"(?<![\w.])\d+(?:\.\d+)?(?![\w.])"
        return re.sub(pattern, "#", expr) == re.sub(pattern, "#", peer)
    return difflib.SequenceMatcher(None, normalized(left["description"])[:800],
                                   normalized(right["description"])[:800], autojunk=False).ratio() >= 0.88


METRIC_ALIASES = {
    "sharpe": "sharpe", "sharperatio": "sharpe", "夏普": "sharpe", "夏普比率": "sharpe",
    "ann_return": "ann_return", "annualizedreturn": "ann_return", "年化收益率": "ann_return", "年化收益": "ann_return",
    "rank_ic": "rank_ic", "rankic": "rank_ic", "ic": "ic", "icir": "icir", "rankicir": "rankicir",
    "max_drawdown": "max_drawdown", "maxdrawdown": "max_drawdown", "最大回撤": "max_drawdown",
    "turnover": "turnover", "换手率": "turnover",
}


def _performance(card):
    performance = {}
    for metric in card["metrics"]:
        name = METRIC_ALIASES.get(normalized(metric["name"]))
        unit = normalized(metric["unit"])
        if not name or unit not in {"", "ratio", "number", "%", "percent", "bps", "bp"}:
            continue
        value = metric["value"] / (100 if unit in {"%", "percent"} else 10000 if unit in {"bp", "bps"} else 1)
        if name in {"max_drawdown", "turnover"}:
            value = -abs(value)
        performance.setdefault((name, normalized(metric["scope"])), value)
    return performance


def compare(candidate, current):
    """Return the direction of improvement for the first shared ranking metric."""
    same_pdf = bool(candidate["source"].get("sha256")) and candidate["source"]["sha256"] == current["source"].get("sha256")
    left, right = candidate["scope"], current["scope"]
    same_universe = (candidate["dataset_id"] and candidate["dataset_id"] == current["dataset_id"]) or (
        left["universe"] and normalized(left["universe"]) == normalized(right["universe"]))
    known_scope = same_universe and left["start"] and left["end"] and left["evaluation"]
    comparable_scope = {**left, "universe": normalized(left["universe"]), "evaluation": normalized(left["evaluation"])}
    other_scope = {**right, "universe": normalized(right["universe"]), "evaluation": normalized(right["evaluation"])}
    if comparable_scope != other_scope or not (same_pdf or known_scope):
        return None
    a, b = _performance(candidate), _performance(current)
    for metric in ("sharpe", "rank_ic", "icir", "rankicir", "ic", "ann_return", "max_drawdown", "turnover"):
        common = [key for key in a if key[0] == metric and key in b]
        if common:
            signs = {(a[key] > b[key]) - (a[key] < b[key]) for key in common} - {0}
            if signs:
                return signs.pop() if len(signs) == 1 else None
    return 0 if a.keys() & b.keys() else None


class FactorLibrary:
    def __init__(self, path):
        path = Path(path).resolve()
        path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(path, timeout=30)
        self.connection.row_factory = sqlite3.Row
        self.connection.executescript("""
            CREATE TABLE IF NOT EXISTS factor_cards (
                row_id INTEGER PRIMARY KEY AUTOINCREMENT, card_id TEXT UNIQUE NOT NULL,
                origin TEXT NOT NULL CHECK(origin IN ('project', 'report')),
                created_at TEXT NOT NULL, payload_json TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS factor_cards_by_origin ON factor_cards(origin, row_id);
            CREATE TABLE IF NOT EXISTS factor_library_state (name TEXT PRIMARY KEY);
        """)
        self._migrate()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.connection.close()

    @staticmethod
    def _decode(row):
        return {**json.loads(row["payload_json"]), "card_id": row["card_id"],
                "row_id": row["row_id"], "created_at": row["created_at"]}

    def page(self, origin, before=None, limit=24):
        if origin not in ORIGINS:
            raise ValueError("知识库分区无效。")
        rows = self.connection.execute(
            "SELECT * FROM factor_cards WHERE origin=? AND (? IS NULL OR row_id<?) ORDER BY row_id DESC LIMIT ?",
            (origin, before, before, limit + 1)).fetchall()
        counts = dict(self.connection.execute("SELECT origin, count(*) FROM factor_cards GROUP BY origin").fetchall())
        items = [self._decode(row) for row in rows[:limit]]
        return {"cards": items, "counts": counts, "next_cursor": items[-1]["row_id"] if len(rows) > limit else None}

    def remove(self, card_id):
        with self.connection:
            return bool(self.connection.execute("DELETE FROM factor_cards WHERE card_id=?", (card_id,)).rowcount)

    def _trim_project(self):
        rows = [self._decode(row) for row in self.connection.execute("SELECT * FROM factor_cards WHERE origin='project'")]

        def rank(card):
            sharpe = max((value for key, value in _performance(card).items() if key[0] == "sharpe"), default=-math.inf)
            return card["manual"], card["source"].get("decision") == "accept", not card["source"].get("flags"), sharpe, card["row_id"]

        rows.sort(key=rank, reverse=True)
        self.connection.executemany("DELETE FROM factor_cards WHERE card_id=?", [(row["card_id"],) for row in rows[PROJECT_LIMIT:]])

    def _add(self, cards):
        active = [self._decode(row) for row in self.connection.execute("SELECT * FROM factor_cards ORDER BY row_id")]
        results = []
        replaced = set()
        for card in cards:
            matches = [item for item in active if similar(card, item)]
            comparisons = [compare(card, item) for item in matches]
            if matches and any(comparison != 1 for comparison in comparisons):
                results.append({"title": card["title"], "status": "kept_existing",
                                "existing": [item["title"] for item in matches],
                                "reason": "指标或样本口径不齐，保留已有因子。" if None in comparisons else "已有因子的可比指标较优或持平。"})
                continue
            values = json.dumps(clean_json(card), ensure_ascii=False, allow_nan=False)
            card_id = "factor_" + digest([card["origin"], card["title"], card["expression"], card["dataset_id"], card["source"]])[:24]
            for item in matches:
                self.connection.execute("DELETE FROM factor_cards WHERE card_id=?", (item["card_id"],))
                active.remove(item)
                replaced.add(item["card_id"])
            stamp = now_utc()
            row = self.connection.execute("INSERT INTO factor_cards(card_id,origin,created_at,payload_json) VALUES (?,?,?,?)",
                                          (card_id, card["origin"], stamp, values))
            active.append({**card, "card_id": card_id, "row_id": row.lastrowid, "created_at": stamp})
            results.append({"title": card["title"], "status": "replaced" if matches else "added", "card_id": card_id,
                            "existing": [item["title"] for item in matches]})
        self._trim_project()
        live = {row[0] for row in self.connection.execute("SELECT card_id FROM factor_cards")}
        for item in results:
            if item.get("card_id") and item["card_id"] not in live:
                if item["card_id"] in replaced:
                    item.update(status="superseded", reason="本批次保留了表现更好的相似因子。")
                else:
                    item.update(status="pruned", reason="项目因子库保留排名较高的条目。")
        return results

    def add(self, cards):
        with self.connection:
            self.connection.execute("BEGIN IMMEDIATE")
            return self._add(cards)

    def _migrate(self):
        marker = "development_feedback_v1"
        if self.connection.execute("SELECT 1 FROM factor_library_state WHERE name=?", (marker,)).fetchone():
            return
        with self.connection:
            self.connection.execute("BEGIN IMMEDIATE")
            if self.connection.execute("INSERT OR IGNORE INTO factor_library_state VALUES (?)", (marker,)).rowcount == 0:
                return
            if not self.connection.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='records'").fetchone():
                return
            cards = []
            rows = self.connection.execute("SELECT * FROM records WHERE kind='feedback' AND split='development' ORDER BY row_id")
            for row in rows:
                payload = json.loads(row["payload_json"])
                metrics = payload.get("metrics") or {}
                reviewer = payload.get("reviewer") or {}
                formula = payload.get("expression")
                if (payload.get("verification") != "ours_in_sample_backtest_and_stability" or not formula
                        or not eligible_metrics(metrics, reviewer.get("decision"))):
                    continue
                cards.append(make_card({
                    "title": formula[:240], "description": reviewer.get("reasoning") or formula,
                    "family": row["family"], "dataset_id": row["dataset_id"], "expression": formula,
                    "scope": {"end": row["data_end"], "evaluation": "development"},
                    "metrics": [{"name": key, "value": metrics[key]} for key in PROJECT_METRICS if finite(metrics.get(key))],
                }, "project", source={"run_id": row["run_id"], "expression_id": payload.get("expression_id"),
                                     "observed_at": row["available_at"], "decision": reviewer.get("decision"),
                                     "flags": (payload.get("stability") or {}).get("flags") or []}))
            self._add(cards)

    def snapshot(self, research_end, knowledge_cutoff, limit=1000):
        cutoff = timestamp(knowledge_cutoff)
        records = []
        rows = self.connection.execute("SELECT * FROM factor_cards ORDER BY row_id DESC")
        for row in rows:
            card = self._decode(row)
            end = card["scope"]["end"]
            published = card["source"].get("published_on")
            available = card["source"].get("observed_at") or card["created_at"]
            if (end and end > research_end) or available > cutoff or (published and published > cutoff[:10]):
                continue
            if (card["origin"] == "report" or card["manual"]) and (not end or not published or published > research_end):
                continue
            payload = {key: card[key] for key in ("origin", "title", "family", "dataset_id", "expression", "scope", "source")}
            payload["description"] = card["description"][:800]
            payload["metrics"] = card["metrics"][:12] if end else []
            outcome = "unmeasured"
            if card["origin"] == "project" and not card["manual"]:
                outcome = "positive" if card["source"].get("decision") == "accept" else "inconclusive"
            records.append({"kind": "factor", "record_id": card["card_id"], "row_id": card["row_id"],
                            "dataset_id": card["dataset_id"], "family": card["family"], "data_end": end or None,
                            "available_at": available, "split": "development" if card["origin"] == "project" else "report",
                            "outcome": outcome,
                            "payload": payload})
            if len(records) >= limit:
                break
        return MemorySnapshot(research_end, cutoff, records, limit)
