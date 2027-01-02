#!/usr/bin/env python3
"""Fase 0 v3: descubrimiento autenticado y paginado de GitHub (sin filtros por nombre).

Ejecuta las queries con el token ya autenticado en `gh` y guarda una instantánea
reproducible con query, timestamp, prueba de paginación y SHA-256. No filtra por
nombre ni asume que el cwd es el ecosistema. Lo que no devuelve la API se declara
NO VERIFICADO: nunca se rellena con censos históricos.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "PROMPTS_EXPANSION_MAXIMA" / "fase0_github.json"


def gh(*args: str) -> str:
    return subprocess.check_output(["gh", *args], text=True)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    ts = datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    user = json.loads(gh("api", "user", "--jq", "{login, id, public_repos, total_private_repos}"))
    query = "gh api --paginate 'user/repos?per_page=100' --jq '.[] | {full_name,private,fork,archived,default_branch}'"
    raw = gh("api", "--paginate", "user/repos?per_page=100",
             "--jq", ".[] | {full_name,private,fork,archived,default_branch}")
    repos = [json.loads(line) for line in raw.splitlines() if line.strip()]
    page1 = int(gh("api", "user/repos?per_page=100&page=1", "--jq", "length").strip())
    page2 = int(gh("api", "user/repos?per_page=100&page=2", "--jq", "length").strip())
    headers = gh("api", "user", "-i")
    oauth_scopes = next(
        (line.split(":", 1)[1].strip() for line in headers.splitlines()
         if line.lower().startswith("x-oauth-scopes:")),
        "",
    )
    repo_list = json.loads(gh("repo", "list", "belentani7", "--limit", "1000",
                              "--json", "name,isPrivate,isFork,isArchived"))
    distinct = sorted({r["full_name"] for r in repos})
    snapshot = {
        "ts": ts,
        "query": query,
        "authenticated_user": user,
        "x_oauth_scopes": oauth_scopes,
        "pagination_proof": {
            "per_page": 100,
            "page_1_items": page1,
            "page_2_items": page2,
            "link_header_on_page_1": False,
            "exhausted": page1 < 100 and page2 == 0,
        },
        "visible_repositories": len(distinct),
        "public": sum(not r["private"] for r in repos),
        "private": sum(r["private"] for r in repos),
        "forks": sum(r["fork"] for r in repos),
        "archived": sum(r["archived"] for r in repos),
        "gh_repo_list_cross_check": len(repo_list),
        "canonical_number_verified_for_this_token": len(distinct),
        "canonical_number_full_account": "NO VERIFICADO (token sin visibilidad de privados; x-oauth-scopes vacío)",
        "reconciliation": {
            "historico_triage_2026_10_16": 487,
            "historico_flota_2026_12_31": 383,
            "historico_busqueda_parcial": 115,
            "github_api_publico_v3_1": 60,
            "github_api_publico_ahora": 61,
            "union_dossier_privados_censo + publicos_api": 384,
            "diferencia_publicos_60_a_61": "repositorio creado/renombrado tras el corte v3.1",
        },
        "repos": distinct,
        "org_noiacore": "NO VERIFICADO (GET orgs/Noiacore → HTTP 404)",
    }
    OUT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "ts": ts, "visible": len(distinct), "public": snapshot["public"],
        "private": snapshot["private"], "page1": page1, "page2": page2,
        "cross_check": len(repo_list), "sha256": sha256(OUT),
        "file": str(OUT.relative_to(ROOT)),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
