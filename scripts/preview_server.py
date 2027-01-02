#!/usr/bin/env python3
"""Servidor estático de preview para la superficie elevated v3.1.

- Escucha en 0.0.0.0 (requerido por el proxy de preview).
- Lista blanca de rutas y extensiones: nunca sirve .git, secretos ni código Python.
- Cabeceras de seguridad equivalentes a vercel.json.
- Uso: python3 scripts/preview_server.py [puerto]
"""
import hashlib
import http.server
import mimetypes
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765

ALLOWED_EXT = {
    ".html", ".css", ".js", ".json", ".svg", ".png", ".jpg", ".jpeg", ".webp",
    ".ico", ".md", ".csv", ".jsonl", ".webmanifest", ".txt", ".xml",
}
ALLOWED_PREFIXES = {
    "PROMPTS_EXPANSION_MAXIMA/", "assets/", "brand/", "docs/", "plataforma/",
    "producto/", "site/", "core/", "tests/", "tools/",
}
ALLOWED_ROOT_FILES = {
    "index.html", "404.html", "accesibilidad.html", "accessibility.html",
    "aviso-legal.html", "docs.html", "privacidad.html", "hero.css", "hero.js",
    "README.md", "CHANGELOG.md", "SECURITY.md", "BIBLIA.md", "AGENTS.md",
    "vercel.json", "manifest.webmanifest",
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


def safe_path(raw: str):
    rel = raw.split("?", 1)[0].split("#", 1)[0].lstrip("/") or "index.html"
    rel = os.path.normpath(rel)
    if rel.startswith("..") or os.path.isabs(rel):
        return None
    p = (ROOT / rel).resolve()
    if not str(p).startswith(str(ROOT.resolve()) + os.sep):
        return None
    posix = p.relative_to(ROOT).as_posix()
    if posix not in ALLOWED_ROOT_FILES and not any(posix.startswith(x) for x in ALLOWED_PREFIXES):
        return None
    if p.suffix.lower() not in ALLOWED_EXT:
        return None
    return p if p.is_file() else None


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        p = safe_path(self.path)
        if p is None:
            self.send_error(403, "Not in preview allowlist")
            return
        body = p.read_bytes()
        ctype = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype in ("application/json", "application/javascript"):
            ctype += "; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("ETag", '"' + hashlib.sha256(body).hexdigest()[:32] + '"')
        for k, v in HEADERS.items():
            self.send_header(k, v)
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass  # cliente cerró la conexión antes de recibir el cuerpo completo

    do_HEAD = do_GET

    def log_message(self, fmt, *args):
        sys.stderr.write("[preview] " + (fmt % args) + "\n")


class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    srv = Server(("0.0.0.0", PORT), Handler)
    print(f"PREVIEW LISTENING 0.0.0.0:{PORT} root={ROOT}", flush=True)
    srv.serve_forever()
