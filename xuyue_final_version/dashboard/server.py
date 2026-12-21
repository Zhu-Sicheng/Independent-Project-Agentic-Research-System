"""Loopback-only HTTP service for the dashboard and its run journal."""

import json
import re
import sqlite3
import threading
from dataclasses import asdict
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from agent1.core import clean_json, read_json
from agent6.pipeline import MEMORY_DB, OUTPUT_ROOT, PipelineOptions, run_pipeline, stage_settings
from agent6.run_state import LiveRun, read_events
from agent7.report import MAX_PDF_BYTES, import_report
from research.common import text
from research.gateway import build_client, local_environment
from research.library import FactorLibrary, make_card
from research.memory import recent_records

ASSETS = Path(__file__).with_name("static")
STATIC = {"/": ("index.html", "text/html; charset=utf-8"),
          "/style.css": ("style.css", "text/css; charset=utf-8"),
          "/app.js": ("app.js", "text/javascript; charset=utf-8")}
RUN_ID = re.compile(r"[0-9]{8}T[0-9]{6}Z_[a-f0-9]{8}")
FACTOR_ID = re.compile(r"[A-Za-z0-9_]{1,128}")


class DashboardServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, port, *, output_root=OUTPUT_ROOT, memory_db=MEMORY_DB,
                 defaults=None, pipeline=run_pipeline, report_import=import_report):
        self.output_root, self.memory_db = Path(output_root), Path(memory_db)
        self.defaults = defaults or PipelineOptions()
        self.pipeline = pipeline
        self.report_import = report_import
        self.run_lock = threading.Lock()
        self.worker = None
        self.latest_run = None
        super().__init__(("127.0.0.1", port), Handler)

    def launch(self, options):
        with self.run_lock:
            if self.worker is not None and self.worker.is_alive():
                return None
            run = LiveRun(self.output_root, options)
            self.worker = threading.Thread(
                target=self.pipeline, kwargs={"options": options, "run": run, "memory_db": self.memory_db}, name=run.id,
            )
            self.latest_run = run
            self.worker.start()
            return run.id

    def run_path(self, run_id):
        if not RUN_ID.fullmatch(run_id):
            raise FileNotFoundError()
        path = (self.output_root / run_id).resolve()
        if path.parent != self.output_root.resolve() or not (path / "run_state.json").is_file():
            raise FileNotFoundError()
        return path

    def history(self):
        entries = []
        for directory in sorted(self.output_root.glob("*"), reverse=True):
            if not RUN_ID.fullmatch(directory.name):
                continue
            try:
                state = self.state_for(self.run_path(directory.name))
            except (OSError, ValueError):
                continue
            entries.append({key: state[key] for key in ("run_id", "status", "started_at", "options", "round")})
            if len(entries) >= 40:
                break
        return entries

    def state_for(self, root):
        latest = self.latest_run
        if latest is not None and latest.id == root.name:
            state = latest.snapshot()
        else:
            state = read_json(root / "run_state.json")
        worker = self.worker
        if state["status"] in {"queued", "running"} and (worker is None or not worker.is_alive() or worker.name != root.name):
            state.update(status="interrupted", stop_reason="本机服务已停止或这次运行由另一进程启动。")
        return state


class Handler(BaseHTTPRequestHandler):
    def handle(self):
        try:
            super().handle()
        except (ConnectionResetError, BrokenPipeError):
            pass

    def _loopback(self):
        port = self.server.server_address[1]
        allowed = {f"127.0.0.1:{port}", f"localhost:{port}"}
        if port == 80:
            allowed.update({"127.0.0.1", "localhost"})
        origin = self.headers.get("Origin")
        return self.headers.get("Host") in allowed and (not origin or origin in {f"http://{host}" for host in allowed})

    def _reply(self, code, data, content_type):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; img-src 'self' data:; object-src 'none'; frame-ancestors 'none'")
        self.end_headers()
        try:
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _json(self, code, data):
        body = json.dumps(clean_json(data), ensure_ascii=False, allow_nan=False).encode("utf-8")
        self._reply(code, body, "application/json; charset=utf-8")

    def _api_error(self, code, message):
        self._json(code, {"error": message})

    def do_GET(self):
        if not self._loopback():
            self._api_error(HTTPStatus.FORBIDDEN, "仅允许从本机访问。")
            return
        target = urlsplit(self.path)
        query = parse_qs(target.query)
        try:
            self._get(target.path, query)
        except FileNotFoundError:
            self._api_error(HTTPStatus.NOT_FOUND, "找不到所选运行或制品。")
        except (TypeError, ValueError) as error:
            self._api_error(HTTPStatus.BAD_REQUEST, str(error))
        except (OSError, sqlite3.Error):
            self._api_error(HTTPStatus.SERVICE_UNAVAILABLE, "本机数据正在更新，请稍后再试。")

    def _get(self, path, query):
        if path in STATIC:
            name, content_type = STATIC[path]
            self._reply(HTTPStatus.OK, (ASSETS / name).read_bytes(), content_type)
            return
        if path == "/api/options":
            try:
                self._check_models()
                model_ready = True
            except ValueError:
                model_ready = False
            try:
                self._report_client()
                report_ready = True
            except ValueError:
                report_ready = False
            self._json(HTTPStatus.OK, {"defaults": asdict(self.server.defaults), "llm_configured": model_ready,
                                       "report_configured": report_ready})
            return
        if path == "/api/runs":
            self._json(HTTPStatus.OK, {"runs": self.server.history()})
            return
        if path == "/api/memory":
            before = query.get("before", [None])[0]
            kind = query.get("kind", [None])[0]
            cursor = int(before) if before is not None else None
            if cursor is not None and not 0 < cursor < 2**63:
                raise ValueError("知识库翻页参数无效。")
            self._json(HTTPStatus.OK, recent_records(self.server.memory_db, kind=kind, before=cursor))
            return
        if path == "/api/knowledge":
            origin = query.get("origin", ["project"])[0]
            before = query.get("before", [None])[0]
            cursor = int(before) if before is not None else None
            if cursor is not None and not 0 < cursor < 2**63:
                raise ValueError("知识库翻页参数无效。")
            with FactorLibrary(self.server.memory_db) as library:
                self._json(HTTPStatus.OK, library.page(origin, before=cursor))
            return
        if path.startswith("/api/runs/"):
            self._run_get(path, query)
            return
        raise FileNotFoundError()

    def _run_get(self, path, query):
        run_id, _, resource = path[len("/api/runs/"):].partition("/")
        root = self.server.run_path(run_id)
        if resource in {"", "state"}:
            self._json(HTTPStatus.OK, self.server.state_for(root))
            return
        if resource == "events":
            cursor = int(query.get("cursor", ["0"])[0])
            if not 0 <= cursor < 2**63:
                raise ValueError("事件游标无效。")
            self._json(HTTPStatus.OK, read_events(root / "events.jsonl", cursor))
            return
        if resource == "summary.csv":
            self._reply(HTTPStatus.OK, (root / "summary.csv").read_bytes(), "text/csv; charset=utf-8")
            return
        if resource == "evaluations":
            path = root / "evaluations.json"
            self._json(HTTPStatus.OK, read_json(path) if path.is_file() else [])
            return
        if resource.startswith("plot/") and FACTOR_ID.fullmatch(resource.removeprefix("plot/")):
            identity = resource.removeprefix("plot/")
            plot = (root / "display" / identity / "pnl.png").resolve()
            if plot.is_relative_to(root):
                self._reply(HTTPStatus.OK, plot.read_bytes(), "image/png")
                return
        raise FileNotFoundError()

    def do_POST(self):
        if not self._loopback():
            self._api_error(HTTPStatus.FORBIDDEN, "仅允许从本机访问。")
            return
        target = urlsplit(self.path)
        try:
            if target.path == "/api/reports":
                self._import_report(parse_qs(target.query))
            elif target.path in {"/api/runs", "/api/knowledge"}:
                self._post_json(target.path)
            else:
                self._api_error(HTTPStatus.NOT_FOUND, "未知请求。")
        except (TypeError, ValueError) as error:
            self._api_error(HTTPStatus.BAD_REQUEST, str(error))
        except (OSError, sqlite3.Error):
            self._api_error(HTTPStatus.SERVICE_UNAVAILABLE, "本机数据暂时无法写入，请稍后重试。")

    def _body(self, maximum, error):
        size = int(self.headers.get("Content-Length", "0"))
        if not 0 < size <= maximum:
            raise ValueError(error)
        data = self.rfile.read(size)
        if len(data) != size:
            raise ValueError("请求内容传输不完整。")
        return data

    def _post_json(self, path):
        if self.headers.get_content_type() != "application/json":
            self._api_error(HTTPStatus.UNSUPPORTED_MEDIA_TYPE, "请求内容必须为 JSON。")
            return
        values = json.loads(self._body(25000, "请求为空或超出长度限制。"))
        if not isinstance(values, dict):
            raise ValueError("请求须为 JSON 对象。")
        if path == "/api/knowledge":
            source = {"report_title": text(values["reference"], "来源", 240)} if values.get("reference") else {}
            if values.get("published_on"):
                source["published_on"] = values["published_on"]
            card = make_card(values, values.get("origin"), source=source, manual=True)
            with FactorLibrary(self.server.memory_db) as library:
                result, = library.add([card])
            self._json(HTTPStatus.OK, result)
            return
        options = PipelineOptions.from_dict({**asdict(self.server.defaults), **values})
        if options.mode == "llm":
            self._check_models()
        run_id = self.server.launch(options)
        if run_id is None:
            self._api_error(HTTPStatus.CONFLICT, "已有一次研究运行正在执行。")
            return
        self._json(HTTPStatus.ACCEPTED, {"run_id": run_id})

    def _import_report(self, query):
        if self.headers.get_content_type() != "application/pdf":
            self._api_error(HTTPStatus.UNSUPPORTED_MEDIA_TYPE, "请选择 PDF 文件。")
            return
        data = self._body(MAX_PDF_BYTES, "请选择 32 MB 以内的非空 PDF。")
        filename = query.get("filename", ["report.pdf"])[0]
        client = self._report_client()
        try:
            result = self.server.report_import(data, filename, client, self.server.memory_db)
        except RuntimeError as error:
            self._api_error(HTTPStatus.BAD_GATEWAY, str(error).replace(client.api_key, "[credential]"))
            return
        self._json(HTTPStatus.OK, result)

    def do_DELETE(self):
        if not self._loopback():
            self._api_error(HTTPStatus.FORBIDDEN, "仅允许从本机访问。")
            return
        prefix = "/api/knowledge/"
        path = urlsplit(self.path).path
        identity = path.removeprefix(prefix)
        if not path.startswith(prefix) or not re.fullmatch(r"factor_[0-9a-f]{24}", identity):
            self._api_error(HTTPStatus.NOT_FOUND, "找不到所选因子。")
            return
        try:
            with FactorLibrary(self.server.memory_db) as library:
                removed = library.remove(identity)
            self._json(HTTPStatus.OK, {"removed": removed})
        except (OSError, sqlite3.Error):
            self._api_error(HTTPStatus.SERVICE_UNAVAILABLE, "知识库暂时无法写入，请稍后重试。")

    def _report_client(self):
        settings = {"max_retries": self.server.defaults.api_max_attempts - 1,
                    "retry_wait_seconds": self.server.defaults.api_retry_wait_seconds}
        return build_client(7, settings, local_environment())

    def _check_models(self):
        env = local_environment()
        for stage in (1, 2, 3, 6):
            settings = stage_settings(stage)["llm"] if stage < 4 else {}
            build_client(stage, settings, env)

    def log_message(self, format, *args):
        # The run journal contains application events. Avoid logging every poll.
        return
