# CONTRATO DE EVIDENCIA v3 · MÁQUINA DE ESTADOS Y ESQUEMAS
**Corte 2027-01-02 · Aplica a los 402 proyectos de `PROMPTS_EXPANSION_MAXIMA/`**

## 1. Máquina de estados
```
DISCOVERED ──(inventario autenticado + paginación completa)──▶ BUILT
BUILT ──(typecheck/lint/unit/E2E/axe/perf en verde + gates.csv)──▶ DEPLOYED
DEPLOYED ──(HTTP 200 + sha256(body) + captura + timestamp + comando)──▶ VERIFIED
VERIFIED ──(promoción T3 humana + rollback probado)──▶ PROMOTED
Cualquier fallo o ausencia de medición ──▶ UNVERIFIED / BLOCKED
```
**Regla de oro:** `QUEUED`, `BUILDING`, `INITIALIZING` y «16 despliegues creados» **nunca** son éxito. Sin fila en `evidencias.jsonl`, la afirmación se borra del informe final.

## 2. `evidencias.jsonl` (una fila por afirmación)
```json
{"id":"EV-001","claim":"La URL final responde 200 y sirve el contenido esperado","herramienta":"curl","comando":"curl -fsSL <url> -o body.html","resultado":"HTTP 200","sha256":"<sha256 del cuerpo>","url":"https://...","ts":"2027-01-02T03:00:00Z","estado":"VERIFIED"}
```
Campos obligatorios: `id`, `claim`, `herramienta`, `comando`, `resultado`, `sha256`, `url`, `ts`, `estado`.

## 3. `gates.csv`
```csv
proyecto,puerta,valor_medido,umbral,herramienta,artefacto,estado
<repo>,lighthouse_movil,,>=85,lighthouse,report.json,UNVERIFIED
<repo>,axe_critical_serious,,0,axe,axe.json,UNVERIFIED
<repo>,unit_coverage,,>=80,pytest,coverage.xml,UNVERIFIED
<repo>,lcp_s,,<=2.5,lighthouse,report.json,UNVERIFIED
```
Sin valor medido ⇒ `UNVERIFIED`, nunca «hecho».

## 4. Niveles de agencia (T0–T3)
| Nivel | Autorizado | Compuerta |
|---|---|---|
| T0 | Leer, auditar, inventariar, medir | Ninguna |
| T1 | Escribir en rama nueva + PR | CI verde + CODEOWNERS |
| T2 | Desplegar preview | `dry-run → plan → apply`, lote máximo, rollback |
| T3 | `main`/prod, force-push, borrado/papelera, rotación de claves, DNS, pagos, datos personales, legal | **Propuesta escrita + espera humana** |

## 5. Salidas por fase
`inventario.json` · `grafo.json` · `evidencias.jsonl` · `gates.csv` · `blockers.md` · `next.md` · `SUPUESTOS.md`.
Informe final: **VERIFICADO / NO VERIFICADO / BLOQUEADO**, con responsable y fecha.

## 6. Preservación y reproducibilidad
Copias 3-2-1 con `sha256` y prueba de restauración fechada; archivar antes de borrar; dedup por `sha256` de contenido; Software Heritage (SWHID) + Zenodo DOI por release; `LICENSE` por repo; ADRs, CHANGELOG, runbooks, carta de sucesión.
