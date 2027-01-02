#!/usr/bin/env python3
"""Public static preview; request data is never interpreted as a filesystem path."""
from __future__ import annotations

import hashlib
import http.server
import sys
from pathlib import Path
from types import MappingProxyType

try:
    from .build_pages import FILES
except ImportError:
    from build_pages import FILES

ROOT = Path(__file__).resolve().parent.parent
CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".svg": "image/svg+xml",
    ".webmanifest": "application/manifest+json; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".xml": "application/xml; charset=utf-8",
}
HEADERS = {
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "X-Frame-Options": "SAMEORIGIN",
    "Permissions-Policy": "geolocation=(), microphone=(), camera=()",
    "Content-Security-Policy": (
        "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; "
        "script-src 'self' 'unsafe-inline'; manifest-src 'self'; base-uri 'self'; "
        "form-action 'self'; frame-ancestors 'self'"
    ),
    "Cache-Control": "public, max-age=60",
}


def public_assets():
    """Snapshot only build-defined public files, independent of HTTP requests."""
    assets = {}
    for name in FILES:
        path = (ROOT / name).resolve(strict=True)
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError(f"Invalid public asset: {name}")
        content = path.read_bytes()
        content_type = CONTENT_TYPES[path.suffix]
        headers = (
            ("Content-Type", content_type),
            ("Content-Length", str(len(content))),
            ("ETag", '"' + hashlib.sha256(content).hexdigest()[:32] + '"'),
        )
        assets["/" + name] = (path, content, headers)
    assets["/"] = assets["/index.html"]
    return MappingProxyType(assets)


ASSETS = public_assets()


def lookup(raw: str):
    return ASSETS.get(raw.split("?", 1)[0])


def safe_path(raw: str):
    entry = lookup(raw)
    return entry[0] if entry is not None else None


class Handler(http.server.BaseHTTPRequestHandler):
    def respond(self, send_body: bool):
        entry = lookup(self.path)
        if entry is None:
            self.send_error(403, "Not in preview allowlist")
            return
        _, body, headers = entry
        self.send_response(200)
        for key, value in (*headers, *HEADERS.items()):
            self.send_header(key, value)
        self.end_headers()
        if send_body:
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass

    def do_GET(self):
        self.respond(True)

    def do_HEAD(self):
        self.respond(False)


class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    with Server(("0.0.0.0", port), Handler) as srv:
        print(f"PREVIEW LISTENING 0.0.0.0:{port}", flush=True)
        srv.serve_forever()
