"""Local-only HTTP server on 127.0.0.1:15500."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo_payload
from .web import PAGE
PORT = 15500
class H(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else body.encode()
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/": self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health": self._send(200, json.dumps({"ok": True, "agente": "ara1550", "porta": PORT}))
        elif self.path == "/api/demo": self._send(200, json.dumps(analyze(demo_payload()), ensure_ascii=False))
        else: self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/check": return self._send(404, json.dumps({"error": "not found"}))
        try:
            n = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(n) or b"{}")
            self._send(200, json.dumps(analyze(payload), ensure_ascii=False))
        except Exception as e: self._send(400, json.dumps({"error": str(e)}))
    def log_message(self, *args): pass
def serve(port=PORT):
    print(f"ARA 1550 at http://127.0.0.1:{port} (local only)")
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
