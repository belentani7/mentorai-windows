"""Pruebas de calidad del motor, el currículo y la CLI offline."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from cli.mentorai_cli import MentorAIApp
from core.assistant_engine import AssistantEngine
from core.learning_flow import LearningFlow
from core.local_store import LocalStore

ROOT = Path(__file__).resolve().parents[2]
KB = ROOT / "knowledge_base"
CURRICULUM = ROOT / "data" / "curriculum.json"


@pytest.fixture
def engine() -> AssistantEngine:
    return AssistantEngine(KB)


@pytest.fixture
def store(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> LocalStore:
    monkeypatch.setenv("HOME", str(tmp_path))
    return LocalStore()


def test_engine_ignores_corrupt_and_non_dict_kb_files(tmp_path: Path) -> None:
    (tmp_path / "01_bad.json").write_text("{corrupto", encoding="utf-8")
    (tmp_path / "02_list.json").write_text("[1, 2, 3]", encoding="utf-8")
    (tmp_path / "03_ok.json").write_text(
        json.dumps({"cd": {"explanation": "Cambiar directorio"}}), encoding="utf-8"
    )
    engine = AssistantEngine(tmp_path)
    assert list(engine.knowledge_base) == ["cd"]
    assert engine.knowledge_base["cd"]["source"] == "03_ok.json"
    assert engine.knowledge_base["cd"]["category"] == "03 Ok"


def test_engine_missing_kb_directory_stays_empty(tmp_path: Path) -> None:
    engine = AssistantEngine(tmp_path / "no_existe")
    assert engine.knowledge_base == {}
    assert engine.search_topics() == []


def test_engine_query_validation_and_redaction(engine: AssistantEngine) -> None:
    assert engine.process_query(123)["status"] == "error"  # type: ignore[arg-type]
    assert engine.process_query("   ")["status"] == "error"
    assert engine.process_query("x" * 12_001)["status"] == "error"
    redacted = engine.redact_sensitive_data("contacto: alias@ejemplo.com y token abc")
    assert "alias@ejemplo.com" not in redacted
    assert "[CONFIDENCIAL]" in redacted


def test_engine_search_and_paths(engine: AssistantEngine) -> None:
    all_topics = engine.search_topics()
    assert len(all_topics) >= 35
    assert engine.search_topics("zzzz_no_existe_zzzz") == []
    paths = engine.get_learning_paths()
    assert paths and all(isinstance(p["title"], str) for p in paths)
    assert all(lesson["key"] in engine.knowledge_base for p in paths for lesson in p["topics"])


def test_engine_exact_and_fuzzy_match(engine: AssistantEngine) -> None:
    assert engine.process_query("¿Cómo funciona git clone?")["matched_term"] == "git clone"
    assert engine.process_query("pyton")["matched_term"] is not None
    assert engine.process_query("zzzzqqqqxxyy")["status"] != "ok"


@pytest.mark.parametrize(
    "mutation",
    [
        {"rules": {"executes_commands": True}},
        {"rules": {"asks_personal_data": True}},
        {"diagnosis": {"questions": []}},
        {"diagnosis": {"questions": [{"id": "q", "options": []}]}},
        {"paths": {"vacias": {"lessons": []}}},
    ],
)
def test_curriculum_rejects_invalid_definitions(
    engine: AssistantEngine, store: LocalStore, tmp_path: Path, mutation: dict
) -> None:
    data = json.loads(CURRICULUM.read_text(encoding="utf-8"))
    data.update(mutation)
    target = tmp_path / "curriculum.json"
    target.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError):
        LearningFlow(engine, store, target)


def test_curriculum_rejects_unknown_diagnosis_weight(
    engine: AssistantEngine, store: LocalStore, tmp_path: Path
) -> None:
    data = json.loads(CURRICULUM.read_text(encoding="utf-8"))
    data["diagnosis"]["questions"][0]["options"][0]["weights"] = {"ruta_falsa": 1}
    target = tmp_path / "curriculum.json"
    target.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="ruta desconocida"):
        LearningFlow(engine, store, target)


def test_cli_menu_navigation_without_shell(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))
    answers = iter(["2", "", "3", "", "5", "", "6", "es", "8", "6", "9"])
    monkeypatch.setattr("builtins.input", lambda *_args, **_kwargs: next(answers))
    app = MentorAIApp()
    app.run()
    out = capsys.readouterr().out
    assert "Temas disponibles" in out or "temas" in out.lower()
    assert "MENTORAI" in out
    assert not app.running


def test_cli_question_and_history_flow(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))
    answers = iter(["1", "¿Cómo uso git clone?", "s", "", "4", "", "9"])
    monkeypatch.setattr("builtins.input", lambda *_args, **_kwargs: next(answers))
    app = MentorAIApp()
    app.run()
    out = capsys.readouterr().out
    assert "git clone" in out
