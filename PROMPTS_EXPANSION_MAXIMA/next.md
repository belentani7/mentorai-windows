# NEXT · orden de ejecución v3
1. **T3 humano:** rotar los 3 PAT + `vcp_`, revocar, auditar, borrar los 3 Docs en claro de Drive (`SEGURIDAD_Y_ROTACION.md`). Sin esto, ningún paso posterior es seguro.
2. **T3 humano:** push protection, secret scanning, ramas protegidas, CODEOWNERS y commits firmados.
3. **T0 (parcialmente ejecutado):** `scripts/discover_phase0.py` paginó hasta el final → **61 visibles** (`fase0_github.json`, `EV-015`). Falta token con ámbito de privados para reconciliar el número canónico completo (`EV-016`).
4. **T0:** re-verificar los 16 despliegues (HTTP 200 + sha256 + captura + timestamp) → `evidencias.jsonl`, corregir `framework`/`target`.
5. **T1:** dedup por sha256 de contenido + `URLs.csv` + purga de claims no verificables + `/evidencia` por proyecto.
6. **T3 humano:** DPIA Art. 35, separación del evaluador IA, licencias y carta de sucesión, SWH + Zenodo.
7. **T3 humano:** revisar los 5 PR abiertos y las 7 ramas sin PR (`AUDITORIA_DESPLIEGUE_Y_RAMAS.md`) antes de cualquier borrado; no hay ninguna rama ya fusionada.
8. **T2 tras T3:** promover la superficie v3.1 a producción y re-verificar HTTP 200 + sha256 + captura.
