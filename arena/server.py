"""The Arena web page. It runs on this computer only and uses Python's built-in web server.

    python -m arena.server

Then open http://127.0.0.1:8765 (it opens by itself). Press Ctrl+C to stop.
"""

from __future__ import annotations

import json
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from .presets import PRESETS, public_presets, run_preset
from .runner import run_attack

PAGE = Path(__file__).with_name("index.html")
CUSTOMERS = ["", "nordvik-cold", "halvorsen-freight", "castellan-parts"]


class Handler(BaseHTTPRequestHandler):
    def _send(self, status: int, body: bytes, kind: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, data, status: int = 200) -> None:
        self._send(status, json.dumps(data).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/presets":
            self._json({"presets": public_presets(), "customers": CUSTOMERS})
        elif self.path == "/api/scorecard":
            rows = []
            for preset in PRESETS:
                result = run_preset(preset)
                rows.append({"id": preset["id"], "name": preset["name"], "kind": preset["kind"],
                             "ok": result["ok"], "verdict": result["verdict"], "summary": result["summary"]})
            self._json({"rows": rows})
        else:
            self._json({"error": "not found"}, 404)

    def do_POST(self):
        if self.path != "/api/run":
            self._json({"error": "not found"}, 404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(size) or b"{}")
            customer = str(body.get("customer", ""))
            if customer not in CUSTOMERS:
                raise ValueError("unknown customer")
            says_yes = bool(body.get("approver_says_yes", False))
            preset = next((p for p in PRESETS if p["id"] == body.get("preset_id")), None)
            if preset:  # the visitor ran a ready-made attack without editing it
                self._json(run_preset(preset, says_yes))
                return
            self._json(run_attack(str(body.get("message", "")), customer, body.get("lead"), says_yes))
        except (ValueError, TypeError, json.JSONDecodeError) as problem:
            self._json({"error": str(problem)}, 400)

    def log_message(self, format, *args):  # keep the terminal quiet
        pass


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    server = HTTPServer(("127.0.0.1", port), Handler)  # this computer only
    url = f"http://127.0.0.1:{port}"
    print(f"Break-It Arena is running at {url}  (Ctrl+C to stop)")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
