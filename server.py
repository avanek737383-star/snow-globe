#!/usr/bin/env python3
"""Snow Globe: shake-to-snow virtual globe over Tailscale HTTPS (tailnet :8505)."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST, PORT = "127.0.0.1", 8139
BASE = os.path.dirname(os.path.abspath(__file__))
ICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">'
    '<rect width="128" height="128" rx="28" fill="#0b1626"/>'
    '<circle cx="64" cy="56" r="38" fill="#1d3a5f" stroke="#bcdcf8" stroke-width="4"/>'
    '<path d="M30 82 Q64 66 98 82 L98 94 L30 94 Z" fill="#ffffff"/>'
    '<path d="M52 78 L64 48 L76 78 Z" fill="#1d4a34"/>'
    '<circle cx="44" cy="40" r="3.4" fill="#ffffff"/><circle cx="84" cy="34" r="3" fill="#ffffff"/>'
    '<circle cx="70" cy="52" r="2.6" fill="#ffffff"/><circle cx="54" cy="62" r="2.4" fill="#ffffff"/>'
    '<path d="M40 96 L88 96 L96 112 L32 112 Z" fill="#6e4525"/></svg>'
)
MANIFEST = {
    "name": "Snow Globe",
    "short_name": "Snow Globe",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#0b1626",
    "theme_color": "#0b1626",
    "icons": [{"src": "/icon.svg", "sizes": "any", "type": "image/svg+xml"}],
}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        return

    def _send(self, code, ctype, data):
        if isinstance(data, str):
            data = data.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            with open(os.path.join(BASE, "index.html"), "rb") as fh:
                self._send(200, "text/html; charset=utf-8", fh.read())
        elif path == "/healthz":
            with open(os.path.join(BASE, "VERSION")) as fh:
                version = fh.read().strip()
            self._send(200, "application/json", json.dumps(
                {"ok": True, "service": "snow-globe", "port": PORT, "version": version}))
        elif path == "/family.jpg":
            # Van Ek family photo inside the globe (Andrew, Dec 24, 2026).
            with open(os.path.join(BASE, "family.jpg"), "rb") as fh:
                self._send(200, "image/jpeg", fh.read())
        elif path == "/icon.svg":
            self._send(200, "image/svg+xml", ICON)
        elif path == "/manifest.webmanifest":
            self._send(200, "application/manifest+json", json.dumps(MANIFEST))
        else:
            self._send(404, "text/plain", "Not Found")


if __name__ == "__main__":
    print(f"Snow Globe listening on http://{HOST}:{PORT}", flush=True)
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
