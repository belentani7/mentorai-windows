# BLOCKERS · v3 legacy-grade
**Corte 2027-01-02 · Ninguno de estos elementos está VERIFICADO**

| ID | Bloqueo | Estado | Nivel | Responsable | Cómo desbloquear |
|---|---|---|---|---|---|
| B-01 | 3 PAT de GitHub y token `vcp_` expuestos en Drive | `BLOCKED` | T3 | Propietario | Rotar, revocar, auditar uso, borrar Docs en claro, pasar a gestor (`SEGURIDAD_Y_ROTACION.md` §2.1-2.2) |
| B-02 | Cuenta completa (con privados) no verificable: token con `x-oauth-scopes` vacío; 61 visibles paginados hasta el final | `NO VERIFICADO` | T3 | Propietario | Token con ámbito de lectura de privados; reconciliar 487/383/115/60/61/384 → un único canónico (`fase0_github.json`, `EV-015`/`EV-016`) |
| B-03 | 16 despliegues previos sin HTTP 200 + sha256 + captura | `UNVERIFIED` | T2 | Agente tras T3 | Re-verificar uno a uno; corregir `framework` falseado y `target` real |
| B-04 | Ramas protegidas, push protection, secret scanning y gitleaks no confirmados: `403 Resource not accessible by integration` | `BLOQUEADO` | T3 | Propietario | Token con permisos de administración de seguridad; aplicar en los repos canónicos y registrar evidencia (`EV-017`) |
| B-05 | DPIA Art. 35 pendiente para datos Art. 9 (Cruzando el Charco, Trama Trans, Manos Abiertas) | `BLOCKED` | T3 | Propietario + DPO | DPIA documentada antes de tocar datos reales |
| B-06 | Evaluador IA Anexo III.3(b) no separado del tutor | `BLOCKED` | T3 | Propietario | Arquitectura de evaluador aislado + humano en bucle antes de 2-dic-2027 |
| B-07 | `tests/ui_smoke.py` no ejecutado: falta `libGL.so.1` en el sandbox | `UNVERIFIED` | T1 | Entorno CI | Instalar librerías GL del sistema y ejecutar con `QT_QPA_PLATFORM=offscreen` |
| B-08 | SWHID / Zenodo DOI y prueba de restauración 3-2-1 no generados | `UNVERIFIED` | T3 | Propietario | Archivar releases, probar restore fechado |
| B-09 | 12 ramas remotas divergentes (5 PR abiertos): ninguna absorbida por `main` | `BLOCKED` | T3 | Propietario | Revisar PR #2/#3/#12/#15/#16 y cerrar las 7 sin PR antes de borrar (`AUDITORIA_DESPLIEGUE_Y_RAMAS.md`) |
| B-10 | egress a `vercel.app`/`github.io` → `HTTP=000` (`SSL_ERROR_SYSCALL`) + `vcp_` no rotado ⇒ **0/16 despliegues externos `VERIFIED`**; `READY/PROMOTED` no se acepta como cierre | `BLOQUEADO` | T3 | Propietario + Entorno | Rotar `vcp_`, re-verificar cada URL con HTTP 200 + sha256 + captura + timestamp desde red autorizada (`EV-018`) |

**Cierre v3 (tres listas con responsable y evidencia):** `VERIFICADO_NO_VERIFICADO_BLOQUEADO.md`
