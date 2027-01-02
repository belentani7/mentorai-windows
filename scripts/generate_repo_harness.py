#!/usr/bin/env python3
"""Generador de arnés estándar de CI/calidad para repositorios del ecosistema.

Genera un paquete mínimo reproducible (`.github/workflows/ci-quality.yml`,
`SECURITY.md` y `.gitleaks.toml`) para repositorios que carecen de workflows CI,
conforme a la auditoría `PROMPTS_EXPANSION_MAXIMA/AUDITORIA_61_REPOS_HARNESS.md`.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

CI_WORKFLOW = """name: CI Quality Gate

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

permissions:
  contents: read

jobs:
  quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.11"
      - name: Check repository hygiene
        run: |
          python3 -m compileall -q .
          if [ -f requirements-dev.txt ]; then pip install -r requirements-dev.txt; fi
          if command -v pytest >/dev/null 2>&1 && [ -d tests ]; then pytest -q; fi
"""

SECURITY_MD = """# Política de Seguridad

- No subas secretos, tokens (`ghp_`, `github_pat_`, `vcp_`, `sk-`) ni credenciales en claro.
- Usa gestores de secretos y rotación periódica (T3).
- Reporta vulnerabilidades de forma privada al propietario del repositorio.
"""

GITLEAKS_TOML = """title = "Ecosistema Belentani Gitleaks Config"

[extend]
useDefault = true
"""


def generate_harness(target_dir: Path, overwrite: bool = False) -> list[Path]:
    """Escribe los archivos del arnés en `target_dir` y devuelve las rutas creadas."""
    files = {
        target_dir / ".github" / "workflows" / "ci-quality.yml": CI_WORKFLOW,
        target_dir / "SECURITY.md": SECURITY_MD,
        target_dir / ".gitleaks.toml": GITLEAKS_TOML,
    }
    written: list[Path] = []
    for path, content in files.items():
        if path.exists() and not overwrite:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        written.append(path)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description="Genera un arnés CI/seguridad estándar.")
    parser.add_argument("target", type=Path, help="Directorio destino del arnés")
    parser.add_argument("--overwrite", action="store_true", help="Sobrescribir si ya existen")
    args = parser.parse_args()
    created = generate_harness(args.target, overwrite=args.overwrite)
    print(f"HARNESS_OK files={len(created)} target={args.target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
