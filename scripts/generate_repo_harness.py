#!/usr/bin/env python3
"""Generate a conservative, stack-aware baseline CI and security harness."""
from __future__ import annotations

import argparse
import os
import tempfile
from pathlib import Path

CI_WORKFLOW = """name: CI Quality Gate

on:
  push:
    branches: [main, master]
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: quality-${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  quality:
    runs-on: ubuntu-latest
    timeout-minutes: 25
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
        with:
          fetch-depth: 0
          persist-credentials: false
      - uses: actions/setup-go@924ae3a1cded613372ab5595356fb5720e22ba16
        with:
          go-version: '1.25.x'
          cache: false
      - name: Scan Git history for secrets
        run: |
          set -euo pipefail
          go install github.com/zricethezav/gitleaks/v8@107a41827bb6698dbbff756b2300537774a1d84c
          "$(go env GOPATH)/bin/gitleaks" git --redact --no-banner --exit-code 1 .
      - name: Detect supported stacks
        id: stack
        shell: bash
        run: |
          set -euo pipefail
          python3 - <<'PY'
          import os
          import subprocess
          from pathlib import Path

          tracked = subprocess.check_output(["git", "ls-files", "-z"])
          paths = [Path(os.fsdecode(p)) for p in tracked.split(b"\\0") if p]
          python = any(p.suffix == ".py" for p in paths)
          node = Path("package.json").is_file()
          nested = any(p.name == "package.json" and p.parent != Path(".") for p in paths)
          js = any(p.suffix in {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs"} for p in paths)
          with open(os.environ["GITHUB_OUTPUT"], "a") as out:
              print(f"python={str(python).lower()}", file=out)
              print(f"node={str(node).lower()}", file=out)
          if nested and not node:
              raise SystemExit("Nested Node projects require a repository-specific workflow")
          if js and not node:
              raise SystemExit("JS/TS detected without root package.json; configure explicit checks")
          if not python and not node:
              raise SystemExit("No supported application stack detected; configure explicit checks")
          PY
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0
        if: steps.stack.outputs.python == 'true'
        with:
          python-version: '3.11'
      - name: Python dependencies, tests and audit
        if: steps.stack.outputs.python == 'true'
        run: |
          set -euo pipefail
          python -m pip install pytest==8.3.5 pip-audit==2.9.0
          if [ -f requirements.txt ]; then python -m pip install -r requirements.txt; fi
          if [ -f requirements-dev.txt ]; then python -m pip install -r requirements-dev.txt; fi
          if [ -f setup.py ] || [ -f setup.cfg ] || { [ -f pyproject.toml ] && grep -Eq '^\\[(build-system|project|tool\\.poetry)\\]' pyproject.toml; }; then
            python -m pip install .
          fi
          python -m compileall -q .
          python -m pytest -q
          python -m pip_audit
      - uses: actions/setup-node@249970729cb0ef3589644e2896645e5dc5ba9c38
        if: steps.stack.outputs.node == 'true'
        with:
          node-version: '22'
      - name: Node dependency audit, checks and build
        if: steps.stack.outputs.node == 'true'
        run: |
          set -euo pipefail
          if [ ! -f package-lock.json ] && [ ! -f npm-shrinkwrap.json ]; then
            echo "::error::npm lockfile required; configure the correct package manager"
            exit 1
          fi
          npm ci
          npm audit --audit-level=high
          npm test
          npm run lint --if-present
          npm run typecheck --if-present
          npm run build --if-present
          node -e 'const s=require("./package.json").scripts||{}; for(const k of ["lint","typecheck","build"]) if(!s[k]) console.log("NOT CONFIGURED: "+k)'
"""

SECURITY_MD = """# Política de seguridad

- No incluyas secretos ni credenciales en el código, logs o artefactos.
- Usa gestores de secretos, permisos mínimos y rotación ante incidentes.
- Reporta vulnerabilidades de forma privada al propietario del repositorio;
  no publiques información explotable en issues públicos.
- El CI base no sustituye una revisión de amenazas específica del producto.
- Los controles omitidos o no configurados no son evidencias de aprobación.
"""

GITLEAKS_TOML = """title = "Ecosistema Belentani Gitleaks Config"

[extend]
useDefault = true
"""


def _check_path(root: Path, relative: Path) -> Path:
    """Reject symlinks, including dangling links, before any file is written."""
    path = root
    for part in relative.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError(f"Refusing symbolic link: {path}")
    if path.exists() and not path.is_file():
        raise ValueError(f"Expected regular file: {path}")
    for parent in path.parents:
        if parent == root.parent:
            break
        if parent.exists() and not parent.is_dir():
            raise ValueError(f"Expected directory: {parent}")
    return path


def generate_harness(
    target_dir: Path, overwrite: bool = False, *, dry_run: bool = False
) -> list[Path]:
    """Return written (or planned) paths, preserving existing files by default."""
    if target_dir.is_symlink():
        raise ValueError(f"Refusing symbolic link: {target_dir}")
    root = target_dir.absolute()
    if root.exists() and not root.is_dir():
        raise ValueError(f"Expected directory: {root}")
    templates = {
        Path(".github/workflows/ci-quality.yml"): CI_WORKFLOW,
        Path("SECURITY.md"): SECURITY_MD,
        Path(".gitleaks.toml"): GITLEAKS_TOML,
    }
    # Preflight the complete plan, including existing destination directories.
    plan = [(_check_path(root, rel), text) for rel, text in templates.items()]
    plan = [(path, text) for path, text in plan if overwrite or not path.exists()]
    if dry_run:
        return [path for path, _ in plan]

    written = []
    for path, text in plan:
        path.parent.mkdir(parents=True, exist_ok=True)
        if not overwrite:
            # Exclusive creation also guards against a concurrent file creation.
            try:
                with path.open("x", encoding="utf-8", newline="\n") as stream:
                    stream.write(text)
            except FileExistsError:
                continue
        else:
            # Replacement is explicit; write the complete file before replacing.
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", newline="\n",
                dir=path.parent, delete=False
            ) as stream:
                temp = Path(stream.name)
                try:
                    stream.write(text)
                except BaseException:
                    stream.close()
                    temp.unlink(missing_ok=True)
                    raise
            try:
                os.replace(temp, path)
            finally:
                temp.unlink(missing_ok=True)
        written.append(path)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a standard CI/security harness.")
    parser.add_argument("target", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        paths = generate_harness(args.target, args.overwrite, dry_run=args.dry_run)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"HARNESS_ERROR: {exc}\n")
    for path in paths:
        print(f"{'PLAN' if args.dry_run else 'WRITE'} {path}")
    print(f"{'DRY_RUN' if args.dry_run else 'HARNESS_WRITTEN'} files={len(paths)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
