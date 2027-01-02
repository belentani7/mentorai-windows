# Changelog — mentorai-windows

## [No publicado]

### Añadido (2027-01-02)
- `core/learning_flow.py` y `data/curriculum.json`: flujo completo de aprendizaje
  offline (diagnóstico → lección → ejercicio con corrección → progreso local →
  exportación de apuntes), validado contra la base de conocimiento instalada.
- `cli/mentorai_cli.py`: la opción 8 pasa a ofrecer el flujo guiado completo y
  `clear_screen` deja de invocar un shell (`os.system`), coherente con la promesa
  de no ejecutar comandos.
- `core/local_store.py`: `get_completed_topics()` para consultar el progreso sin
  crear registros; `core/assistant_engine.py`: `redact_sensitive_data()` pública.
- `tests/unit/test_learning_flow.py`: 13 pruebas nuevas, incluido el recorrido E2E
  de la CLI y la redacción de secretos en la exportación de apuntes.
- `plataforma/PLATAFORMA.md` y `docs/ROADMAP.md`: contratos y estado verificado
  de los cinco módulos de la plataforma.
- `PROMPTS_EXPANSION_MAXIMA/`: biblioteca de 403 prompts de ampliación máxima por
  proyecto de Google Drive y GitHub, con índice navegable y manifiesto.
- `PROMPTS_EXPANSION_MAXIMA/` elevada a **v3 legacy-grade**: las 402 fichas de
  proyecto y el maestro incorporan máquina de estados
  `DISCOVERED→BUILT→DEPLOYED→VERIFIED→PROMOTED`, agencia T0–T3,
  dato≠instrucción, puertas numéricas, legal/pedagogía y bloque ejecutable v3.
- Añadidos `00_PROMPT_V3_COMPACTO_CLI.md` (5.661 caracteres verificados),
  `CONTRATO_EVIDENCIA.md`, `SEGURIDAD_Y_ROTACION.md`, `BLOCKERS.md`, `next.md`,
  `SUPUESTOS.md`, `gates.csv` y `evidencias.jsonl`. El incidente de credenciales
  de Drive queda documentado como `BLOQUEADO · T3` (rotación humana).
- Superficies elevadas a **v3.1 · Google 2027 best practices**
  (`docs/GOOGLE_2027_BEST_PRACTICES.md`): `PROMPTS_EXPANSION_MAXIMA/INDEX.html`
  conserva las 407 entradas y añade Material 3 Expressive adaptado al CANON,
  tonal surfaces, muelles CSS, 48 px de objetivo, contraste alto, command
  palette `Ctrl+K`, filtros por arquetipo y panel de verdad; `index.html` y
  `hero.css` adoptan la misma doctrina sin romper el shader WebGL.
- `scripts/preview_server.py`: preview estático con lista blanca, cabeceras de
  seguridad y ETag SHA-256; verificado HTTP 200 + sha256 + bloqueo `/.git/config`
  con HTTP 403. `AUDITORIA_DESPLIEGUE_Y_RAMAS.md` documenta el hallazgo T0:
  las 12 ramas remotas son divergentes con `main`, por lo que no se borró ninguna.
- Salidas de fase v3 completadas: `inventario.json`, `grafo.json` (842 nodos),
  `web_gates.json`, `SUPERFICIES.md` y `scripts/check_web_surfaces.py`
  (29/29 puertas estáticas). Superficies históricas marcadas `canonical` +
  `noindex` en lugar de borradas (T3).
- Pasada de calidad máxima sin rotaciones: `ruff` y `mypy` limpios en los
  módulos tocados, 48 pruebas pytest, cobertura del 86% en
  `assistant_engine`/`learning_flow`/`local_store`/`mentorai_cli`, y
  `site_2027.css` con mejora progresiva (skip-link, foco visible, 48 px,
  `prefers-reduced-motion`/`prefers-contrast`) en las páginas secundarias.

### Corregido (2026-11-25)
- `tests/multilingual_tests.py` y `tests/usability_tests_kid.py`: rutas absolutas
  `/home/ubuntu/asistente_educativo` sustituidas por rutas relativas a la raíz; ambas
  suites ejecutan en cualquier máquina y fallan (exit 1) si falla alguna comprobación.
- `tests/test_payment_flow.py`: el directorio de pruebas pasa de `/tmp/mentorai_test`
  compartido a un `mkdtemp` aislado que se limpia al terminar.
- `core/payment_manager.py`: verificación de firma de webhook en tiempo constante
  (`hmac.compare_digest`), `validate_license` falla en cerrado ante JSON/fechas
  corruptas (sin excepciones al caller), IDs de sesión con `secrets` en lugar de MD5.
- `core/updater.py`: `rollback_update` bloqueado (fail closed); antes ejecutaba
  `shutil.rmtree(app_dir)` sobre el directorio de la aplicación. `except` desnudo
  sustituido por excepciones concretas.
- `core/local_store.py`: descifrado de pregunta y respuesta independiente; un
  registro corrupto ya no oculta el otro campo.
- `core/logger_manager.py`: ruta `/home/ubuntu/asistente_educativo` eliminada del
  demo; `get_all_logs` tolera líneas corruptas.
- `tools/validate_repository.py`: omite `.venv`, `node_modules`, `dist` y demás
  directorios generados (antes reportaba falsos "binarios Windows").
- `scripts/doctor.py`: `catalogo.json` valida el esquema real (`repo`/`familia`/`estado`).
- `.gitignore`: `CONTRIBUTING.md` y `CODE_OF_CONDUCT.md` dejan de ignorarse
  (doctor los exige; ahora existen en el repo).
- `index.html`: título/og reales, meta description útil, stack list relleno con el
  stack real, skip-link, contenido estático (sin JS para el primer pintado),
  URLs absolutas para og:image y canonical.
- `vercel.json`: eliminado el `builds` que referenciaba un `package.json` inexistente
  y el rewrite que enviaba todo a `/site/`; configuración estática con cabeceras de
  seguridad (X-Content-Type-Options, Referrer-Policy, X-Frame-Options,
  Permissions-Policy, Content-Security-Policy).
- CI: runtimes de GitHub Actions migrados a Node 24 (checkout@v7, setup-python@v7,
  upload-artifact@v7, codeql-action@v4, gitleaks-action@v3); `cryptography` del job
  de seguridad fijada al mismo patch que `requirements-windows.txt` (50.0.2; la
  43.0.3 anterior contradecía el pin); clave `permissions` duplicada eliminada;
  workflow `ci.yml` (placeholder) sustituido por una puerta rápida real;
  pasos de pytest y tests de pago añadidos.
- CI: job de gitleaks con `fetch-depth: 0` — con el shallow clone por defecto el
  binario fallaba con exit 1 (no era detección de fugas). `.gitleaks.toml` nuevo:
  allowlist acotada a los fixtures falsos de `tests/smoke_runtime.py` y
  `tests/penetration_testing.py`.

### Seguridad (2026-11-25)
- Comparación de firma de webhook en tiempo constante; licencia corrupta no abre
  el producto; rollback destructivo deshabilitado.

### Rendimiento (2026-11-25)
- `site-hero.js` (bundle React minificado, 147 036 B) retirado del camino crítico:
  el hero es HTML estático + WebGL propio (`hero.js`). Peso de JS de la landing:
  153 539 B → 7 429 B (−95%).
- `hero.js`: degradación elegante cuando WebGL o la compilación fallan,
  `prefers-reduced-motion` pinta un único fotograma, pausa con `visibilitychange`.

### Añadido (2026-11-25)
- `pytest.ini`, `requirements-dev.txt`, `tests/__init__.py`, `tests/unit/__init__.py`.
- Tests nuevos: `test_local_store.py`, `test_payment_manager.py`,
  `test_updater_rollback.py`, `test_e2e_happy_path.py`; `test_engine.py` con asserts.
- `CONTRIBUTING.md` y `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1).
- `Makefile`: `check` = doctor + validador + pytest + humo.
- `site-hero.js` archivado como `archive/prototypes/site-hero.react-bundle.js`.

### Añadido
- AGENTS.md con reglas de desarrollo del proyecto
- .gitleaks.toml con reglas personalizadas para el ecosistema Belentani
- CODEOWNERS con revisión requerida de @belentani7
- SECURITY.md con política de reporte de vulnerabilidades
- CODE_OF_CONDUCT.md (Contributor Covenant 2.1)
- CHANGELOG.md (este archivo)

<!-- repo-forge:changelog:inicio -->
# Changelog

Formato: [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).
Versionado: [SemVer](https://semver.org/lang/es/).

## [No publicado]

### Añadido

- Ficha de máximo potencial, marca, plataforma y fases de monetización (`plataforma/`).
- Banco de datos canónico (`data/`) y doctor de reglas (`scripts/doctor.py`).
- Gobernanza pública: contribución, conducta, seguridad y plantillas de GitHub.

<!-- repo-forge:changelog -->
<!-- repo-forge:changelog:fin -->
