"""Regression tests for the CI/security harness."""
from __future__ import annotations

from pathlib import Path

import pytest

from scripts.generate_repo_harness import CI_WORKFLOW, generate_harness


def test_generate_harness_creates_expected_files(tmp_path: Path) -> None:
    created = generate_harness(tmp_path)
    assert len(created) == 3
    assert (tmp_path / ".github/workflows/ci-quality.yml").read_text(
        encoding="utf-8"
    ) == CI_WORKFLOW
    assert (tmp_path / "SECURITY.md").is_file()
    assert (tmp_path / ".gitleaks.toml").is_file()
    assert generate_harness(tmp_path) == []


def test_generate_harness_respects_no_overwrite(tmp_path: Path) -> None:
    sec = tmp_path / "SECURITY.md"
    sec.write_text("custom", encoding="utf-8")
    assert len(generate_harness(tmp_path)) == 2
    assert sec.read_text(encoding="utf-8") == "custom"
    assert len(generate_harness(tmp_path, overwrite=True)) == 3
    assert sec.read_text(encoding="utf-8") != "custom"


def test_dry_run_does_not_create_target(tmp_path: Path) -> None:
    target = tmp_path / "new"
    assert len(generate_harness(target, dry_run=True)) == 3
    assert not target.exists()


def test_symlink_is_rejected_before_writes(tmp_path: Path) -> None:
    outside = tmp_path / "outside"
    outside.mkdir()
    target = tmp_path / "target"
    target.mkdir()
    try:
        (target / ".github").symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip("Symlink creation unavailable on this system")
    with pytest.raises(ValueError, match="symbolic link"):
        generate_harness(target, overwrite=True)
    assert not (target / "SECURITY.md").exists()
    assert list(outside.iterdir()) == []


def test_security_checks_are_executable_and_pinned() -> None:
    import re

    refs = re.findall(r"uses: [^@\s]+@([^\s]+)", CI_WORKFLOW)
    assert len(refs) == 4
    assert all(re.fullmatch(r"[a-f0-9]{40}", ref) for ref in refs)
    for check in (
        "gitleaks",
        "git --redact",
        "python -m pytest -q",
        "python -m pip_audit",
        "npm ci",
        "npm audit --audit-level=high",
        "npm test",
        "persist-credentials: false",
    ):
        assert check in CI_WORKFLOW


def test_invalid_destination_is_rejected_before_writes(tmp_path: Path) -> None:
    (tmp_path / ".gitleaks.toml").mkdir()
    with pytest.raises(ValueError, match="regular file"):
        generate_harness(tmp_path)
    assert not (tmp_path / "SECURITY.md").exists()
