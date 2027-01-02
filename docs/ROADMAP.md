

<!-- repo-forge:docs-roadmap:inicio -->
# Roadmap

## Ahora

- Cerrar las brechas de reglas que el gate marca en rojo.
- Mantener el banco de datos (`data/catalogo.json`) como única fuente de verdad.

## Después

| # | Módulo | Estado | Contrato y verificación |
|---|---|---|---|
| 1 | Motor de lecciones | implementado | `core/learning_flow.py` · `plataforma/PLATAFORMA.md` · `pytest tests/unit/test_learning_flow.py` |
| 2 | Diagnóstico del entorno | implementado | `LearningFlow.diagnose` · sin datos personales ni persistencia |
| 3 | Ejercicios con corrección | implementado | `LearningFlow.check_exercise` · corrección determinista, sin ejecución |
| 4 | Progreso local | implementado | `LocalStore.get_completed_topics` + `complete_topic` · cifrado local |
| 5 | Exportar apuntes | implementado | `LearningFlow.export_notes` / `write_notes` · Markdown con redacción |

## Siguiente incremento pendiente

- Conectar el flujo guiado a la interfaz PyQt5 (`ui/mentorai_windows_ui.py`) con
  navegación por teclado y validación en Windows 11 limpio (no ejecutado en Linux).
- Mantener `data/curriculum.json` y `data/catalogo.json` sincronizados como fuentes
  de verdad locales y ejecutar `make check` en el runner `windows-latest`.

## Criterio de terminado

Un módulo está terminado cuando: tiene contrato en `plataforma/PLATAFORMA.md`, prueba
ejecutada, y una persona ajena puede usarlo sin explicación previa.

<!-- repo-forge:roadmap -->
<!-- repo-forge:docs-roadmap:fin -->
