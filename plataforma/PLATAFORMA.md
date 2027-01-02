

<!-- repo-forge:plataforma-plataforma:inicio -->
# Diseño de plataforma — MentorAI

## Modelo

tutor local de informática (CLI + escritorio), para personas que aprenden Windows, CMD, Python o Git desde cero, sin conexión fiable.

## Principio de diseño

muro cero para el alumno: el conocimiento no se bloquea.

## Módulos

### Motor de lecciones

- **Entrada:** `path_id` e `index` validados contra `data/curriculum.json` y
  `knowledge_base/*.json` instalada.
- **Salida:** `dict` con `topic`, `title`, `explanation`, `steps`, `security_tips`,
  `exercise` (solo `prompt` y `options`, nunca la respuesta correcta) y `completed`.
- **Contrato:** `LearningFlow.get_lesson(path_id, index)`; si el tema del currículo
  no existe en la base de conocimiento, la carga falla en lugar de ofrecer una ruta rota.
- **Prueba:** `tests/unit/test_learning_flow.py::test_lesson_exposes_real_kb_content_without_answer`
  y `test_curriculum_matches_installed_knowledge_base` (`pytest`).

### Diagnóstico del entorno

- **Entrada:** respuestas a preguntas de objetivo, experiencia y preocupación
  (`LearningFlow.diagnose(answers)`). Ninguna pregunta solicita datos personales.
- **Salida:** `DiagnosisResult(path_id, title, scores, explanation)` determinista,
  con desempate por el orden declarado del currículo y sugerencia explícitamente no vinculante.
- **Contrato:** no persiste respuestas, no ejecuta comandos y no consulta red.
- **Prueba:** `test_diagnosis_is_deterministic_and_stores_nothing` y
  `test_diagnosis_requires_valid_answers`.

### Ejercicios con corrección

- **Entrada:** `path_id`, `index` y respuesta (número 1..N o texto normalizado).
- **Salida:** `dict` con `correct`, `explanation`, `correct_answer`, `answer_index`
  y `progress` (solo cuando acierta).
- **Contrato:** corrección determinista contra `data/curriculum.json`; los pasos de
  las lecciones se muestran para leer, nunca se ejecutan; repetir un acierto no
  duplica puntos.
- **Prueba:** `test_exercise_correction_and_idempotent_progress`,
  `test_complete_path_flow` y `test_cli_guided_flow_end_to_end`.

### Progreso local

- **Entrada:** tema superado en `LocalStore.complete_topic(topic)`.
- **Salida:** `Progress` (nivel, puntos, experiencia, racha, temas completados) y
  lista de temas mediante `LocalStore.get_completed_topics()`.
- **Contrato:** SQLite local cifrado con AES-256-GCM y clave protegida mediante
  DPAPI en Windows; idéntico almacén para GUI y CLI; borrado explícito disponible.
- **Prueba:** `tests/unit/test_local_store.py` y `test_exercise_correction_and_idempotent_progress`.

### Exportar apuntes

- **Entrada:** `path_id` opcional, `include_history` opcional y ruta de destino
  elegida por la persona usuaria (`LearningFlow.export_notes` / `write_notes`).
- **Salida:** documento Markdown con progreso por ruta, explicaciones/pasos/consejos
  de seguridad de los temas entendidos y, si se solicita, consultas locales redactadas.
- **Contrato:** generación 100 % local, sin envío a la nube; redacción obligatoria
  de identificadores sensibles antes de incluir cualquier consulta.
- **Prueba:** `test_export_notes_uses_completed_topics_and_redacts_secrets` y
  `test_write_notes_creates_utf8_file`.


## Datos

- lecciones en disco
- estado del sistema
- progreso

## Integraciones

- Ollama opcional
- PowerShell

## Prototipo

[`PROTOTIPO.html`](PROTOTIPO.html) es una página autocontenida, sin dependencias, que
muestra la estructura y la paleta reales. Se abre en cualquier navegador.

## Criterio de terminado

Cada módulo necesita: contrato escrito, prueba ejecutada y una persona ajena capaz de
usarlo sin explicación previa.

<!-- repo-forge:plataforma -->
<!-- repo-forge:plataforma-plataforma:fin -->
