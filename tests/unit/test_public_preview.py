"""Regression: the preview serves only the public build manifest."""
from scripts.preview_server import ASSETS, lookup, safe_path


def test_preview_public_manifest():
    assert lookup("/") is lookup("/index.html")
    assert lookup("/index.html?cache=1") is lookup("/index.html")
    assert safe_path("/index.html").name == "index.html"
    for route in ASSETS:
        assert route == "/" or route.startswith("/")


def test_preview_rejects_nonpublic_paths():
    for path in (
        "/../README.md", "/%2e%2e/README.md", "/.git/config",
        "/README.md", "/docs/HANDOFF.md", "/core/assistant_engine.py",
        "/PROMPTS_EXPANSION_MAXIMA/INDEX.html", "/assets/../index.html",
        "/index.html%0d%0aX-Test:yes",
    ):
        assert lookup(path) is None
