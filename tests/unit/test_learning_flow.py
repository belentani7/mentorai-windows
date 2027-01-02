"""Pruebas del flujo de aprendizaje guiado (diagnostico, ejercicios, progreso, apuntes)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from core.assistant_engine import AssistantEngine
from core.learning_flow import APP_ROOT, DEFAULT_CURRICULUM, LearningFlow
from core.local_store import LocalStore


@pytest.fixture
def engine() -> AssistantEngine:
    return AssistantEngine(APP_ROOT / "knowledge_base")


@pytest.fixture
def flow(engine: AssistantEngine, tmp_path: Path) -> LearningFlow:
    return LearningFlow(engine, LocalStore(tmp_path))


def test_curriculum_matches_installed_knowledge_base(engine: AssistantEngine) -> None:
    curriculum = json.loads(DEFAULT_CURRICULUM.read_text(encoding="utf-8"))
    for path_id, path in curriculum["paths"].items():
        assert path["lessons"], f"Ruta sin lecciones: {path_id}"
        for lesson in path["lessons"]:
            assert lesson["topic"] in engine.knowledge_base
    assert curriculum["rules"]["executes_commands"] is False
    assert curriculum["rules"]["asks_personal_data"] is False
    assert curriculum["rules"]["requires_network"] is False


def test_diagnosis_is_deterministic_and_stores_nothing(flow: LearningFlow) -> None:
    questions = flow.get_diagnosis_questions()
    assert len(questions) >= 3
    for question in questions:
        assert "weights" not in question
        for option in question["options"]:
            assert set(option) == {"id", "label"}

    answers = {questions[0]["id"]: "d", questions[1]["id"]: "d"}
    first = flow.diagnose(answers)
    second = flow.diagnose(answers)
    assert first == second
    assert first.path_id == "security"
    assert "sin datos personales" in first.explanation
    assert flow.store.export_privacy_summary()["history_records"] == 0


def test_diagnosis_requires_valid_answers(flow: LearningFlow) -> None:
    with pytest.raises(ValueError):
        flow.diagnose({})


def test_paths_are_grounded_in_engine_paths(flow: LearningFlow, engine: AssistantEngine) -> None:
    declared = {path["id"] for path in engine.get_learning_paths()}
    paths = flow.list_paths()
    assert {path["id"] for path in paths} == declared
    assert all(path["completed"] == 0 and path["percent"] == 0 for path in paths)


def test_lesson_exposes_real_kb_content_without_answer(flow: LearningFlow) -> None:
    lesson = flow.get_lesson("windows", 0)
    assert lesson["topic"] == "cd"
    assert "cambiar" in lesson["explanation"].lower() or "directorio" in lesson["explanation"].lower()
    assert lesson["steps"]
    assert lesson["security_tips"]
    assert set(lesson["exercise"]) == {"prompt", "options"}
    assert "correct" not in lesson["exercise"]


def test_exercise_correction_and_idempotent_progress(flow: LearningFlow) -> None:
    wrong = flow.check_exercise("windows", 0, "99")
    assert wrong["correct"] is False
    assert wrong["progress"] is None
    assert flow.get_path("windows")["completed"] == 0

    right = flow.check_exercise("windows", 0, "1")
    assert right["correct"] is True
    assert "cd" in right["explanation"].lower()
    assert right["progress"].topics_completed == 1
    assert flow.get_path("windows")["completed"] == 1

    repeat = flow.check_exercise("windows", 0, right["correct_answer"])
    assert repeat["correct"] is True
    assert repeat["progress"].topics_completed == 1  # Sin doble puntuacion.


def test_complete_path_flow(flow: LearningFlow) -> None:
    path = flow.get_path("git")
    for lesson in path["lessons"]:
        assert flow.next_lesson("git") == lesson["index"]
        result = flow.check_exercise("git", lesson["index"], "1")
        assert result["correct"] is True
    completed = flow.get_path("git")
    assert completed["completed"] == completed["total"]
    assert completed["percent"] == 100
    assert flow.next_lesson("git") is None


def test_export_notes_uses_completed_topics_and_redacts_secrets(
    flow: LearningFlow, engine: AssistantEngine
) -> None:
    flow.check_exercise("security", 0, "1")
    flow.store.record_query(
        "Mi correo es persona@ejemplo.com y el token sk-abc1234567890abcdef",
        "Respuesta local",
        "Seguridad",
    )
    notes = flow.export_notes("security", include_history=True)
    assert "# Mis apuntes de MentorAI" in notes
    assert "Seguridad digital práctica" in notes
    assert "Phishing" in notes
    assert "persona@ejemplo.com" not in notes
    assert "sk-abc1234567890abcdef" not in notes
    assert "[CONFIDENCIAL]" in notes
    assert "Sin envio a la nube" in notes
    assert engine.redact_sensitive_data("a@b.com") == "[CONFIDENCIAL]"


def test_write_notes_creates_utf8_file(flow: LearningFlow, tmp_path: Path) -> None:
    flow.check_exercise("windows", 0, "1")
    target = tmp_path / "apuntes.md"
    written = flow.write_notes(target, path_id="windows")
    assert written == target
    content = target.read_text(encoding="utf-8")
    assert "### Cd" in content
    assert "Windows desde cero" in content


def test_invalid_curriculum_is_rejected(
    engine: AssistantEngine, tmp_path: Path
) -> None:
    raw = json.loads(DEFAULT_CURRICULUM.read_text(encoding="utf-8"))
    raw["rules"]["executes_commands"] = True
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(ValueError, match="ejecutar comandos"):
        LearningFlow(engine, LocalStore(tmp_path / "store1"), bad)

    raw["rules"]["executes_commands"] = False
    raw["paths"]["windows"]["lessons"][0]["topic"] = "tema_inexistente"
    bad.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(ValueError, match="Tema no instalado"):
        LearningFlow(engine, LocalStore(tmp_path / "store2"), bad)


def test_invalid_path_or_lesson_raises(flow: LearningFlow) -> None:
    with pytest.raises(KeyError):
        flow.get_path("ruta_inexistente")
    with pytest.raises(IndexError):
        flow.get_lesson("windows", 99)


def test_cli_guided_flow_end_to_end(
    flow: LearningFlow, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    import cli.mentorai_cli as cli_module

    monkeypatch.setattr(cli_module, "LocalStore", lambda: flow.store)
    app = cli_module.MentorAIApp()

    # Diagnostico -> ruta security -> primera leccion -> respuesta correcta -> salir.
    answers = iter(["4", "4", "4", "s", "1", "n"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(answers))
    app.run_diagnosis()
    out = capsys.readouterr().out
    assert "RUTA RECOMENDADA: Seguridad digital práctica" in out
    assert "✓ Correcto" in out
    assert flow.get_path("security")["completed"] == 1

    notes = tmp_path / "apuntes_cli.md"
    export_answers = iter(["n", "n", str(notes), ""])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(export_answers))
    app.export_notes_cli()
    assert "### Phishing" in notes.read_text(encoding="utf-8")
