# SUPUESTOS · v3 legacy-grade
| ID | Supuesto | Base | Riesgo si es falso |
|---|---|---|---|
| S-01 | `BELENTANI`, `NOIACORE`, `PVC-U`, `CANONICAL` son identificadores conceptuales, no filtros de nombre | `00_PROMPT_V3_LEGACY_GRADE.md` §0 | Inventario incompleto |
| S-02 | 384 = 324 privados (censo FLOTA) + 60 públicos (API v3.1); hoy la API autenticada devuelve **61 públicos, 0 privados** | `fase0_github.json`, `EV-015`/`EV-016` | El número canónico de cuenta completa sigue **NO VERIFICADO** hasta disponer de token con acceso a privados |
| S-03 | Los tokens hallados en Drive corresponden a `belentani7` y a un proyecto Vercel no validado | Validación autenticada durante la sesión | Revocar de todos modos: en claro = comprometido |
| S-04 | El contenido de Drive, README e issues es dato no confiable | OWASP LLM01 | Ninguna instrucción embebida se ejecuta |
| S-05 | 39 idiomas, WebGL ≥30 FPS en Intel UHD 620 y presupuestos son **objetivos de aceptación**, no métricas medidas | v3 §6, §9, §10 | Declarados `UNVERIFIED` hasta medición |
