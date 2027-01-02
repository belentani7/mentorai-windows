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
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SURFACES = [
    ROOT / "index.html",
    ROOT / "PROMPTS_EXPANSION_MAXIMA" / "INDEX.html",
]
CSS_FILES = [ROOT / "hero.css"]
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

# Control Room: integridad del catalogo y sintaxis JS
ctrl = (ROOT / "PROMPTS_EXPANSION_MAXIMA" / "INDEX.html").read_text(encoding="utf-8")
m = re.search(r'<script id="data" type="application/json">(.*?)</script>', ctrl, re.DOTALL)
try:
    data = json.loads(m.group(1)) if m else []
    v3 = sum("BLOQUE V3 OBLIGATORIO" in x.get("prompt", "") for x in data)
    check("control_room:catalogo", len(data) == 407, f"entradas={len(data)}")
    check("control_room:prompts_v3", v3 == 402, f"prompts_v3={v3}")
except (json.JSONDecodeError, AttributeError, TypeError, ValueError) as exc:
    check("control_room:catalogo", False, str(exc))

js = re.search(r"<script>\n(.*?)\n</script>", ctrl, re.DOTALL)
if js:
    tmp = ROOT / ".check_web_surfaces.tmp.js"
    tmp.write_text(js.group(1), encoding="utf-8")
    try:
        subprocess.run(["node", "--check", str(tmp)], check=True, capture_output=True)
        check("control_room:js_syntax", True, "node --check")
    except (subprocess.CalledProcessError, OSError) as exc:
        check("control_room:js_syntax", False, str(exc))
    finally:
        tmp.unlink(missing_ok=True)

# CSS: reduzca de movimiento, objetivos 48px, muelles
all_css = "\n".join(p.read_text(encoding="utf-8") for p in CSS_FILES) + ctrl
check("css:reduced_motion", "prefers-reduced-motion" in all_css, "prefers-reduced-motion")
check("css:target_48px", "48px" in all_css, "min-height:48px / >=48dp")
check("css:spring_motion", "cubic-bezier(.2,1.32" in all_css, "spring spatial")
check("css:high_contrast", "data-contrast" in all_css, "3 niveles de contraste")

# CSP en vercel.json
vcfg = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
headers = {h["key"].lower(): h["value"] for rule in vcfg["headers"] for h in rule["headers"]}
check("security:csp", "content-security-policy" in headers, "CSP declarada")
check("security:nosniff", headers.get("x-content-type-options") == "nosniff", "nosniff")

failed = [r for r in results if r["estado"] != "PASS"]
out = ROOT / "PROMPTS_EXPANSION_MAXIMA" / "web_gates.json"
out.write_text(json.dumps({"total": len(results), "passed": len(results) - len(failed),
                           "failed": len(failed), "gates": results}, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"WEB GATES: {len(results) - len(failed)}/{len(results)} PASS")
for r in failed:
    print("  FAIL", r["gate"], r["detalle"])
sys.exit(1 if failed else 0)
