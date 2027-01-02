# Cierre v3 · VERIFICADO / NO VERIFICADO / BLOQUEADO

**Corte:** 2027-01-02T05:47:37Z · **Rama:** `arena/0644e1d4-mentorai-windows` · **PR:** #17 → `main`
**Doctrina:** «aplicado» ≠ «verificado». Toda afirmación sin fila en `evidencias.jsonl` se elimina del informe.
**Responsables:** `Agente` = este workspace · `Propietario` = belentani7 (decisiones T3) · `Entorno` = sandbox/CI.

## 1. VERIFICADO

| Afirmación | Responsable | Evidencia reproducible |
|---|---|---|
| 402 prompts v3 legacy-grade + 407 entradas en `INDEX.html` | Agente | `EV-001`, `PROMPTS_EXPANSION_MAXIMA/MANIFEST.json` |
| Prompt compacto v3 de 5.661 caracteres | Agente | `EV-002`, `00_PROMPT_V3_COMPACTO_CLI.md` |
| 48 pruebas pytest, ruff 0 errores, mypy OK, cobertura 86% en módulos de aprendizaje | Agente | `EV-014`, `EV-003` (obsoleto: 35 → 48 en `gates.csv`), `Makefile` (`make quality`) |
| Control Room v3.1 y landing: HTTP 200 + SHA-256 en preview local; `/.git/config` → 403 | Agente | `EV-005` (`aab49c43…`), `EV-006` (`92368dc8…`), `EV-007` |
| 29/29 puertas estáticas web | Agente | `EV-010`, `web_gates.json`, `scripts/check_web_surfaces.py` |
| 12 ramas remotas divergentes de `origin/main` (ninguna absorbida) | Agente | `EV-008`, `AUDITORIA_DESPLIEGUE_Y_RAMAS.md` |
| Fase 0 autenticada y paginada hasta el final: **61 repositorios visibles** (61 públicos, 0 privados, 2 forks), página 1=61 / página 2=0, cross-check `gh repo list`=61 | Agente | `EV-015`, `fase0_github.json`, `scripts/discover_phase0.py`, `sha256=1a6824ce…` |
| `inventario.json` y `grafo.json` (842 nodos / 841 aristas) generados con reconciliación declarada | Agente | `EV-011`, `EV-012` |

## 2. NO VERIFICADO

| Afirmación | Responsable | Evidencia / motivo |
|---|---|---|
| Número canónico de **toda la cuenta** (incluidos 324 privados del censo FLOTA) | Propietario + Agente | `EV-016`: `x-oauth-scopes` vacío, 0 privados visibles; 383/115/60/30/384 no reconciliables con este token. Único número medido: **61 visibles** |
| Organización `Noiacore` | Propietario | `EV-020`: `GET orgs/Noiacore` → HTTP 404 |
| Inventario completo de releases, Pages, Actions, paquetes, Vercel/Netlify, Supabase, DNS y Drive | Propietario + Agente | `gates.csv` (`inventario_cuenta_completo`); `vercel.list_projects` trunca al centro con `has_next_page:true` |
| **16 despliegues** con HTTP 200 + sha256 + captura + timestamp | Propietario + Entorno | `EV-018`, `EV-004`, `EV-009`: **0 VERIFIED**. `READY/PROMOTED` de la API de Vercel **no se acepta como cierre**; egress a `vercel.app` y `github.io` → `HTTP=000` (`SSL_ERROR_SYSCALL`) |
| Lighthouse móvil ≥85, CWV CrUX p75, INP/CLS reales | Entorno + Agente | `gates.csv` (`lighthouse_movil` UNVERIFIED); sin navegador ni datos CrUX |
| `ui_smoke.py` (PyQt5) | Entorno | `EV-013`, B-07: `ImportError: libGL.so.1`; apt sin red |
| 39 idiomas con nivel de revisión declarado, WebGL ≥30 FPS en Intel UHD 620 | Agente | `SUPUESTOS.md` S-05: **objetivos de aceptación**, sin medición |

## 3. BLOQUEADO

| Bloqueo | Responsable | Evidencia |
|---|---|---|
| 3 PAT de GitHub + `vcp_` en claro; 3 Docs de Drive sin borrar; **no rotado** (por instrucción explícita del usuario) | Propietario | `EV-019`, `B-01`, `SEGURIDAD_Y_ROTACION.md` |
| Push protection, secret scanning, gitleaks, protección de ramas y CODEOWNERS no confirmados | Propietario | `EV-017`: `403 Resource not accessible by integration` en `branches/main/protection` y `secret-scanning/alerts`; `B-04` |
| Promoción a `main` / producción sin revisión humana | Propietario | PR #17 abierto; contrato v3 T3 |
| 12 ramas remotas divergentes, 6 PR abiertos (#2, #3, #12, #15, #16, #17): borrado prohibido | Propietario | `EV-008`, `B-09` |
| DPIA Art. 35, separación del evaluador IA (Anexo III.3(b)), SWH+Zenodo, carta de sucesión | Propietario + DPO | `B-05`, `B-06`, `B-08` |
| 44 vulnerabilidades Dependabot en `main` (5 critical, 24 high, 15 moderate) | Propietario | `git push` remote advisory, 2027-01-02 |
