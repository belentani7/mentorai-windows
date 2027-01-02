# INCIDENTE DE CREDENCIALES Y ORDEN DE EJECUCIÓN v3 (T3 · SOLO HUMANO)
**Corte 2027-01-02 · Clasificación: incidente de exposición, no una tarea automatizable**

## 1. Incidente documentado en esta sesión
Durante la lectura autorizada de Google Drive se localizaron credenciales en claro en tres documentos root (`Sit letra`, `Porta porta`, `Porta`) y la carpeta `CREDENCIAL_GCP_CIFRADA_PRIVADA_2026-11-17`. Se validaron y usaron para verificar identidad/alcance autenticado. **Conforme a la cláusula v3 §5, todo token en claro se considera comprometido.**

| Acción ya ejecutada en la sesión | Evidencia |
|---|---|
| Copias temporales exportadas fuera del checkout, sin escritura en ningún prompt, índice, log ni archivo del repositorio | Escaneo de secretos limpio en `PROMPTS_EXPANSION_MAXIMA/` y en todo el checkout |
| Copias temporales destruidas (sobrescritura + borrado; el sandbox además recicla `/tmp` entre turnos) | `/tmp/belentani_creds` inexistente |
| Ninguna credencial reproducida en este documento ni en respuestas al usuario | Revisión de artefactos |

**Estado:** `BLOQUEADO · T3`. La rotación, revocación y auditoría de uso **no se ejecutan automáticamente**; requieren acción humana del propietario.

## 2. Orden de ejecución para hoy (no negociable el nº1)
1. **Rotar los 3 PAT de GitHub y el token `vcp_`** expuestos; revocar los antiguos y revisar el log de actividad. Trátalos como filtrados.
2. **Eliminar los documentos en claro de Drive** y mover a gestor de secretos; sustituir el PAT clásico por fine-grained con repos concretos y caducidad corta (≤366 días).
3. **Activar push protection + secret scanning** en todos los repos (gratis en públicos) y `gitleaks` en CI.
4. **Ramas protegidas + CODEOWNERS + PR template** en los repos canónicos; commits firmados.
5. **Inventario autenticado completo** (privados incluidos, paginación al final) y reconciliación de conteos → un número canónico con prueba.
6. **Re-verificar los 16 despliegues** con HTTP 200 + `sha256` + captura; corregir `framework` falseado y `target` real (ver §3).
7. **Dedup por contenido (`sha256`)** y `URLs.csv` con canonical/og propios; excluir `.git`/`node_modules` del sync de Drive.
8. **DPIA** para Cruzando el Charco / Trama Trans / Manos Abiertas (RGPD Art. 9 + Art. 35).
9. **Clasificar el tutor IA**: transparencia Art. 50 hoy; separar el evaluador para no caer en Anexo III.3(b) sin preparación.
10. **Página `/evidencia`** con métricas y tests por proyecto; purgar claims no verificables de todos los README.
11. **Software Heritage + Zenodo** en los releases que deban sobrevivir.
12. **Carta de sucesión y matriz de licencias**: quién puede continuar la obra y bajo qué términos.

## 3. Corrección técnica verificada de despliegues
En la API de Vercel, `target` omitido ⇒ **preview** (no production); `projectSettings` es **obligatorio** en el primer despliegue; `"framework": null` es válido para sitios sin framework. El hack de `framework: "astro"` + `buildCommand` no-op **falsifica metadatos y debe prohibirse**. Verificar siempre `readyState` + URL + contenido servido, nunca el eco de la API.

## 4. Fuentes normativas (versión y fecha)
| Estándar / norma | Estado verificado |
|---|---|
| OWASP Top 10 GenAI 2026 | LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Excessive Agency, LLM06 Unbounded Consumption |
| OWASP ASVS 5.0.0 | Estable, mayo 2025 |
| NIST SP 800-218 SSDF v1.1 | Vigente, febrero 2022 |
| SLSA v1.0 | Provenance generada/verificada por la plataforma de build |
| WCAG 2.2 | Recomendación W3C |
| EN 301 549 v4.1.1 | Incorpora WCAG 2.2 (cl.9); **aún no citada en el DOUE** ⇒ referencia legal vigente v3.2.1 |
| EAA (Dir. 2019/882) | Aplicable desde 28-jun-2025; exención servicios <10 empleados y <2 M€ |
| AI Act Art. 50 | Transparencia aplicable desde 2-ago-2026 |
| AI Act Anexo III.3(b) | Evaluar resultados de aprendizaje = alto riesgo; régimen desde 2-dic-2027 |
| RGPD Art. 9 / Art. 35 | Categorías especiales + DPIA en alto riesgo |
| DigComp 2.2 | 5 áreas, 21 competencias, 8 niveles |
| CEFR Companion Volume | Publicado abril 2020 |
| LTI 1.3 Advantage | Integración segura con LMS |
| Open Badges 3.0 / W3C VC 2.0 | Badges como VC firmadas; VC 2.0 Recomendación 15-may-2025 |
| ISO/IEC 25010:2023 | 9 características de calidad de producto |
| Software Heritage / Zenodo | SWHID por *Save code now*; DOI por release de GitHub |
