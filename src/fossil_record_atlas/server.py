"""Local-only HTTP server on 127.0.0.1:16380."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import compute, demo
from .web import PAGE
PORT = 16380
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, body, ctype="application/json"):
        b = body.encode() if isinstance(body, str) else body
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/": self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health": self._send(200, json.dumps({"ok": True, "agente": "ara1638", "porta": PORT}))
        elif self.path == "/api/demo": self._send(200, json.dumps(demo()))
        else: self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/explore": self._send(404, json.dumps({"error": "not found"})); return
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            self._send(200, json.dumps({"input": data, "result": compute(data)}))
        except Exception as e: self._send(400, json.dumps({"error": str(e)}))
def serve():
    print(f"ARA 1638 on http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1", PORT), H).serve_forever()
