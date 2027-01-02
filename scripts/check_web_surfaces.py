#!/usr/bin/env python3
"""Puerta estática de calidad web · Google 2027 best practices + v3.

Comprueba criterios medibles sin navegador (apta para CI). No sustituye a
Lighthouse ni a axe, pero impide regresiones de seguridad, accesibilidad,
rendimiento y veracidad en las superficies estáticas del repositorio.

Uso: python3 scripts/check_web_surfaces.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SURFACES = [
    ROOT / "index.html",
]
CSS_FILES = [ROOT / "hero.css", ROOT / "site_2027.css", ROOT / "assets/a11y.css"]
SECRET_RE = re.compile(
    r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|vcp_[A-Za-z0-9]{20,}|"
    r"sk-[A-Za-z0-9]{20,}|AIza[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}"
)
results: list[dict] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append({"gate": name, "estado": "PASS" if ok else "FAIL", "detalle": detail})


for page in SURFACES:
    txt = page.read_text(encoding="utf-8")
    rel = page.relative_to(ROOT).as_posix()
    for label, pat in [
        ("doctype", r"<!doctype html>"),
        ("lang", r'<html[^>]*\blang="[a-z]{2}"'),
        ("charset", r'<meta charset="utf-8">'),
        ("viewport", r'name="viewport"'),
        ("title", r"<title>.+</title>"),
        ("description", r'name="description"'),
        ("canonical", r'rel="canonical"'),
        ("skip-link", r'class="skip-link"'),
        ("no-external-assets", None),
        ("no-real-secrets", None),
    ]:
        if label == "no-external-assets":
            externals = re.findall(
                r'<(?:script[^>]+src|link[^>]+rel="(?:stylesheet|preload|icon|modulepreload)"[^>]+href)="https?://',
                txt,
            )
            check(f"{rel}:{label}", not externals, f"externos={len(externals)}")
        elif label == "no-real-secrets":
            hits = SECRET_RE.findall(txt)
            check(f"{rel}:{label}", not hits, f"coincidencias={len(hits)}")
        else:
            ok = bool(re.search(pat, txt, re.IGNORECASE))
            check(f"{rel}:{label}", ok, label)

# CSS: reduzca de movimiento, objetivos 48px, muelles
all_css = "\n".join(p.read_text(encoding="utf-8") for p in CSS_FILES)
check("css:reduced_motion", "prefers-reduced-motion" in all_css, "prefers-reduced-motion")
check("css:target_48px", "48px" in all_css, "min-height:48px / >=48dp")
check("css:focus_visible", ":focus-visible" in all_css, "keyboard focus")
check("css:high_contrast", "data-contrast" in all_css, "3 niveles de contraste")

# CSP en vercel.json
vcfg = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
headers = {h["key"].lower(): h["value"] for rule in vcfg["headers"] for h in rule["headers"]}
check("security:csp", "content-security-policy" in headers, "CSP declarada")
check("security:nosniff", headers.get("x-content-type-options") == "nosniff", "nosniff")

check("privacy:development_library_absent", not (ROOT / "PROMPTS_EXPANSION_MAXIMA").exists(), "no internal prompt library")
failed = [r for r in results if r["estado"] != "PASS"]
print(f"WEB GATES: {len(results) - len(failed)}/{len(results)} PASS")
for r in failed:
    print("  FAIL", r["gate"], r["detalle"])
sys.exit(1 if failed else 0)
