# BLOCKERS · v3 legacy-grade
**Corte 2027-01-02 · Ninguno de estos elementos está VERIFICADO**

| ID | Bloqueo | Estado | Nivel | Responsable | Cómo desbloquear |
|---|---|---|---|---|---|
| B-01 | 3 PAT de GitHub y token `vcp_` expuestos en Drive | `BLOCKED` | T3 | Propietario | Rotar, revocar, auditar uso, borrar Docs en claro, pasar a gestor (`SEGURIDAD_Y_ROTACION.md` §2.1-2.2) |
| B-02 | Inventario completo de la cuenta no paginado hasta el final | `UNVERIFIED` | T3 | Propietario | Inventario autenticado con token rotado, paginación completa y reconciliación de 487/383/115/60/384 |
| B-03 | 16 despliegues previos sin HTTP 200 + sha256 + captura | `UNVERIFIED` | T2 | Agente tras T3 | Re-verificar uno a uno; corregir `framework` falseado y `target` real |
| B-04 | Ramas protegidas, push protection, secret scanning y gitleaks no confirmados en los 60 repos | `UNVERIFIED` | T3 | Propietario | Aplicar en los repos canónicos y registrar evidencia |
| B-05 | DPIA Art. 35 pendiente para datos Art. 9 (Cruzando el Charco, Trama Trans, Manos Abiertas) | `BLOCKED` | T3 | Propietario + DPO | DPIA documentada antes de tocar datos reales |
| B-06 | Evaluador IA Anexo III.3(b) no separado del tutor | `BLOCKED` | T3 | Propietario | Arquitectura de evaluador aislado + humano en bucle antes de 2-dic-2027 |
| B-07 | `tests/ui_smoke.py` no ejecutado: falta `libGL.so.1` en el sandbox | `UNVERIFIED` | T1 | Entorno CI | Instalar librerías GL del sistema y ejecutar con `QT_QPA_PLATFORM=offscreen` |
| B-08 | SWHID / Zenodo DOI y prueba de restauración 3-2-1 no generados | `UNVERIFIED` | T3 | Propietario | Archivar releases, probar restore fechado |
| B-09 | 12 ramas remotas divergentes (5 PR abiertos): ninguna absorbida por `main` | `BLOCKED` | T3 | Propietario | Revisar PR #2/#3/#12/#15/#16 y cerrar las 7 sin PR antes de borrar (`AUDITORIA_DESPLIEGUE_Y_RAMAS.md`) |
| B-10 | Vercel: egress restringido en sandbox + token `vcp_` pendiente de rotación ⇒ 0 despliegues externos `VERIFIED` | `BLOCKED` | T3 | Propietario | Rotar `vcp_`, re-verificar cada URL con HTTP 200 + sha256 + captura desde red autorizada |
