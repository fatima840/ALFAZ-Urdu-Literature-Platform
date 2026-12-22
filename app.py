# ALFAZ - prototype. Run: python app.py  -> open http://localhost:8000
# No installs needed (standard library only).
# The whole website (including the global English / Roman / Urdu language system)
# lives in index.html. This server simply serves that file, so there is ONE copy only.
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000  # python app.py 8080
HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(HERE, "index.html")


class H(BaseHTTPRequestHandler):
    def _send(self, code, body=b"", ctype="text/html; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.end_headers()
        if body:
            self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/favicon.ico":
            self._send(204)
            return
        try:
            with open(INDEX, "rb") as f:  # re-read each time so edits show on refresh
                self._send(200, f.read())
        except OSError:
            self._send(500, "index.html not found next to app.py".encode("utf-8"), "text/plain; charset=utf-8")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print(f"Serving: {INDEX}")
    print(f"Open http://localhost:{PORT}")
    HTTPServer(("", PORT), H).serve_forever()
