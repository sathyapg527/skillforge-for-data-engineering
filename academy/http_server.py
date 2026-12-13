"""HTTP routes and local server startup for the classroom portal."""

from __future__ import annotations

import json
import threading
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from .config import DATA_DIR, DEFAULT_PORT, STATIC_DIR
from .curriculum import CLASSES
from .database import AcademyDatabase
from .lab_runner import LabRunner
from .service import AcademyService

STATIC_ASSETS = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/css/styles.css": ("css/styles.css", "text/css; charset=utf-8"),
    "/js/api.js": ("js/api.js", "text/javascript; charset=utf-8"),
    "/js/app.js": ("js/app.js", "text/javascript; charset=utf-8"),
}


def create_request_handler(
    service: AcademyService,
    static_dir: Path = STATIC_DIR,
) -> type[BaseHTTPRequestHandler]:
    """Bind app services and static paths to an isolated request-handler type."""

    class AcademyRequestHandler(BaseHTTPRequestHandler):
        """Translate HTTP requests into application service calls."""

        def log_message(self, format: str, *args: Any) -> None:
            pass

        def _send_json(
            self,
            payload: Any,
            status: HTTPStatus | int = HTTPStatus.OK,
        ) -> None:
            response_body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(response_body)))
            self.end_headers()
            self.wfile.write(response_body)

        def _read_json(self) -> dict[str, Any]:
            content_length = int(self.headers.get("Content-Length", 0))
            if content_length <= 0:
                return {}
            raw_body = self.rfile.read(content_length)
            payload = json.loads(raw_body.decode("utf-8"))
            if not isinstance(payload, dict):
                raise ValueError("Request body must be a JSON object.")
            return payload

        def do_GET(self) -> None:
            request_path = urlsplit(self.path).path
            if request_path == "/api/curriculum":
                self._send_json(service.get_curriculum())
                return
            if request_path == "/api/progress":
                self._send_json(service.get_progress())
                return
            if self._serve_static_asset(request_path):
                return
            self._send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)

        def do_POST(self) -> None:
            request_path = urlsplit(self.path).path
            try:
                body = self._read_json()
            except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as error:
                self._send_json(
                    {"ok": False, "error": f"Invalid JSON: {error}"},
                    HTTPStatus.BAD_REQUEST,
                )
                return

            if request_path == "/api/run-sql":
                self._send_json(service.run_sql(body))
                return
            if request_path == "/api/run-python":
                self._send_json(service.run_python(body))
                return
            if request_path == "/api/complete":
                payload, status = service.complete_class(body)
                self._send_json(payload, status)
                return
            if request_path == "/api/reset-progress":
                self._send_json(service.reset_progress())
                return
            self._send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)

        def _serve_static_asset(self, request_path: str) -> bool:
            """Serve only explicitly registered files from the static folder."""
            asset = STATIC_ASSETS.get(request_path)
            if asset is None:
                return False

            relative_path, content_type = asset
            asset_path = static_dir / relative_path
            response_body = asset_path.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(response_body)))
            self.end_headers()
            self.wfile.write(response_body)
            return True

    return AcademyRequestHandler


def create_service(data_dir: Path = DATA_DIR) -> AcademyService:
    """Build the database and application services used by the HTTP routes."""
    database = AcademyDatabase(data_dir)
    database.initialize()
    lab_runner = LabRunner(database, CLASSES)
    return AcademyService(database, lab_runner, CLASSES)


def start_server(
    port: int = DEFAULT_PORT,
    open_browser: bool = True,
    data_dir: Path = DATA_DIR,
    static_dir: Path = STATIC_DIR,
) -> None:
    """Start the local web server and optionally open the portal in a browser."""
    service = create_service(data_dir)
    handler = create_request_handler(service, static_dir)
    try:
        server = ThreadingHTTPServer(("127.0.0.1", port), handler)
    except OSError:
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)

    url = f"http://127.0.0.1:{server.server_address[1]}"
    print(f"SkillForge for Data Engineering running at {url}")
    print("Press Ctrl+C to stop.")

    if open_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        server.server_close()
