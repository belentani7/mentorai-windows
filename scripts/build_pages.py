"""Build a public static Pages artifact; never publish the repository tree."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "index.html", "docs.html", "privacidad.html", "accesibilidad.html",
    "accessibility.html", "aviso-legal.html", "404.html",
    "hero.css", "hero.js", "site_2027.css", "manifest.webmanifest",
    "robots.txt", "sitemap.xml", "assets/favicon.svg", "assets/a11y.css",
    "brand/og-image.svg",
)

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        self.links.extend(value for key, value in attrs if key in ("href", "src") and value and tag != "base")

def main():
    out = Path(sys.argv[1]).resolve()
    if out.exists():
        raise SystemExit("Output must be a new directory")
    for name in FILES:
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    (out / ".nojekyll").touch()
    for name in FILES:
        if not name.endswith(".html"):
            continue
        parser = Links()
        parser.feed((out / name).read_text(encoding="utf-8"))
        for href in parser.links:
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path:
                continue
            path = unquote(url.path)
            if path.startswith("/mentorai-windows/"):
                path = path.removeprefix("/mentorai-windows/")
            elif path.startswith("/"):
                raise SystemExit(f"Broken project-root path: {name}: {href}")
            dest = (out / Path(name).parent / path).resolve()
            if not dest.is_relative_to(out) or not dest.exists():
                raise SystemExit(f"Missing published link: {name}: {href}")
    print(f"PAGES BUILD PASS: {len(FILES)} public files")

if __name__ == "__main__":
    main()
