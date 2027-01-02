"""Pruebas unitarias para el generador de arneses CI/seguridad."""

from __future__ import annotations

from pathlib import Path

from scripts.generate_repo_harness import generate_harness


def test_generate_harness_creates_expected_files(tmp_path: Path) -> None:
    created = generate_harness(tmp_path)
    assert len(created) == 3
    assert (tmp_path / ".github" / "workflows" / "ci-quality.yml").is_file()
    assert (tmp_path / "SECURITY.md").is_file()
    assert (tmp_path / ".gitleaks.toml").is_file()


def test_generate_harness_respects_no_overwrite(tmp_path: Path) -> None:
    sec = tmp_path / "SECURITY.md"
    sec.write_text("custom", encoding="utf-8")
    created = generate_harness(tmp_path, overwrite=False)
    assert len(created) == 2
    assert sec.read_text(encoding="utf-8") == "custom"
