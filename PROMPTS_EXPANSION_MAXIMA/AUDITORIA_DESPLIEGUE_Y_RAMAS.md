# AUDITORÍA T0 · DESPLIEGUES Y RAMAS (2027-01-02)
**Estado: VERIFICADO para lo observado · NO VERIFICADO para inventario completo · T3 NO EJECUTADO**

## 1. Ramas remotas de `belentani7/mentorai-windows`
Método: `git fetch origin '+refs/heads/*:refs/remotes/origin/*' --no-tags` + `git merge-base --is-ancestor <sha> origin/main` + `gh pr list --state open`.

| Rama | Ancestro de `main` | PR abierto | Clasificación | Acción |
|---|---|---|---|---|
| `main` | — | — | Canónica | Proteger (T3) |
| `arena/0644e1d4-mentorai-windows` | trabajo activo | — | Sesión actual | Conservar |
| `agent/safe-updater-rollback-20261023` | **NO** | #3 | Útil: bloquea rollback destructivo | Revisar/fusionar (T3) |
| `fix/mentor-offline-language-fallback-20261022` | **NO** | #2 | Útil: fallback localizado | Revisar/cerrar tras cotejo con `main` (T3) |
| `repair/2026-11-17-portable-multilingual-tests` | **NO** | #12 | Útil: pruebas portables | Cotejar con `main` y cerrar (T3) |
| `dependabot/pip/cryptography-51.0.1` | **NO** | #15 | Útil: actualización de dependencia | Revisar CI y fusionar (T3) |
| `dependabot/pip/pyqt5-5.15.13` | **NO** | #16 | Útil: actualización de dependencia | Revisar CI y fusionar (T3) |
| `dependabot/github_actions/actions/checkout-7` | **NO** | ninguno | Sin PR activo | Revisar y cerrar (T3) |
| `dependabot/github_actions/actions/setup-python-7` | **NO** | ninguno | Sin PR activo | Revisar y cerrar (T3) |
| `dependabot/github_actions/actions/upload-artifact-7` | **NO** | ninguno | Sin PR activo | Revisar y cerrar (T3) |
| `dependabot/github_actions/gitleaks/gitleaks-action-3` | **NO** | ninguno | Sin PR activo | Revisar y cerrar (T3) |
| `dependabot/pip/pillow-13.0.0` | **NO** | ninguno | Sin PR activo | Revisar y cerrar (T3) |
| `dependabot/pip/pyinstaller-6.22.3` | **NO** | ninguno | Sin PR activo | Revisar y cerrar (T3) |
| `fix/ui-tailwind-format-y-aider-gitignore` | **NO** | ninguno | Sin PR activo; convivencia con `.gitignore` | Revisar y cerrar (T3) |

**Hallazgo crítico de verdad:** **ninguna** de las 12 ramas remotas es ancestro de `origin/main`. Por tanto, **no existe ninguna rama «ya fusionada» que pueda borrarse de forma segura como obsoleta**. Borrarlas sin revisión previa destruiría trabajo divergente (incluidos 5 PR abiertos). Conforme a la cláusula v3 §3, el borrado de ramas es **T3 · SOLO HUMANO** ⇒ **NO SE HA BORRADO NINGUNA RAMA**.

## 2. Despliegues Vercel observados (conector `vercel`, `list_projects`)
Proyectos identificados en las páginas consultadas (paginación parcial; el conector trunca respuestas grandes):
`noiacore-education` (astro, READY/PROMOTED; otro deployment ERROR), `belentani-qr-pro` (vite), `belentani-zion` (READY/PROMOTED), `arte-que-veste` (framework `null`, READY/PROMOTED), `aprende-brasil` (vite), `assurance-pvcu` (READY/PROMOTED + preview READY/STAGED), `pvc-u-frontend` (sin deployments), `deploy-studio` (sin deployments).

**Límite de verdad:** el inventario completo de proyectos y deployments de Vercel está **NO VERIFICADO** (paginación truncada). Además, desde este sandbox no es posible verificar `vercel.app` por red (`curl` → `SSL_ERROR_SYSCALL`, egress restringido a hosts permitidos), por lo que **ningún despliegue externo se certifica como `VERIFIED`** según la regla v3 (exige HTTP 200 + `sha256` del cuerpo + captura + timestamp + comando). Los `readyState: READY` observados vía API se registran como **API-OBSERVED / UNVERIFIED**, nunca como ✅.

## 3. Superficie desplegada en este turno (T2 · preview local verificable)
Se ha elevado y servido una superficie estática completa con cabeceras de seguridad equivalentes a `vercel.json`:
- `PROMPTS_EXPANSION_MAXIMA/INDEX.html` — Control Room v3.1 (407 entradas, 402 prompts v3).
- `index.html` + `hero.css` — landing MentorAI Windows con Material 3 Expressive.
- Resto de páginas estáticas del repositorio y documentos de evidencia.

Verificación: HTTP 200 + `sha256` del cuerpo servido + timestamp + comando en `evidencias.jsonl`.

## 4. Plan T3 (propuesta escrita; espera humana obligatoria)
1. **Rotar** los 3 PAT de GitHub y el token `vcp_` expuestos; revocar y auditar uso.
2. **Revisar los 5 PR abiertos** (#2, #3, #12, #15, #16) antes de cerrar o fusionar ramas; luego limpiar las 7 ramas dependabot/fix sin PR activo.
3. **Proteger** `main` (rama protegida + CODEOWNERS + CI obligatoria + commits firmados).
4. **Promover** a producción únicamente tras verificar HTTP 200 + `sha256` + captura por URL; **no promover** repos con licencia propietaria/obra protegida.
5. **Activar** push protection + secret scanning + `gitleaks` antes de cualquier push masivo.
