"""Flujo de aprendizaje guiado de MentorAI.

Contrato: diagnosis -> leccion -> ejercicio con correccion -> progreso local ->
exportacion de apuntes. Todo determinista, offline y sin ejecutar comandos.

Las lecciones y los ejercicios se validan contra la base de conocimiento
instalada: si un tema del curriculo no existe, la carga falla en lugar de
ofrecer una ruta rota.
"""

from __future__ import annotations

import json
import re
import unicodedata
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from core.assistant_engine import AssistantEngine
from core.local_store import LocalStore, Progress

APP_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CURRICULUM = APP_ROOT / "data" / "curriculum.json"


@dataclass(frozen=True)
class DiagnosisResult:
    path_id: str
    title: str
    scores: dict[str, int]
    explanation: str


class LearningFlow:
    """Orquesta el recorrido pedagogico sobre el motor y el almacen local."""

    def __init__(
        self,
        engine: AssistantEngine,
        store: LocalStore,
        curriculum_path: str | Path | None = None,
    ) -> None:
        self.engine = engine
        self.store = store
        self.curriculum_path = Path(curriculum_path or DEFAULT_CURRICULUM)
        self.curriculum: dict[str, Any] = json.loads(
            self.curriculum_path.read_text(encoding="utf-8")
        )
        self.path_order = tuple(self.curriculum["paths"].keys())
        self._validate_curriculum()

    def _validate_curriculum(self) -> None:
        rules = self.curriculum.get("rules", {})
        if rules.get("executes_commands") or rules.get("asks_personal_data"):
            raise ValueError("El curriculo no puede ejecutar comandos ni pedir datos personales.")
        diagnosis = self.curriculum.get("diagnosis", {})
        if not diagnosis.get("questions"):
            raise ValueError("El curriculo no define preguntas de diagnostico.")
        for question in diagnosis["questions"]:
            if not question.get("options"):
                raise ValueError(f"Pregunta sin opciones: {question.get('id')}")
            for option in question["options"]:
                for key in option.get("weights", {}):
                    if key not in self.curriculum["paths"]:
                        raise ValueError(f"Peso de diagnostico hacia ruta desconocida: {key}")
        for path_id, path in self.curriculum["paths"].items():
            lessons = path.get("lessons") or []
            if not lessons:
                raise ValueError(f"Ruta sin lecciones: {path_id}")
            for lesson in lessons:
                topic = lesson.get("topic")
                if topic not in self.engine.knowledge_base:
                    raise ValueError(f"Tema no instalado en la base de conocimiento: {topic}")
                exercise = lesson.get("exercise") or {}
                options = exercise.get("options") or []
                correct = exercise.get("correct")
                if len(options) < 2 or not isinstance(correct, int) or not 0 <= correct < len(options):
                    raise ValueError(f"Ejercicio invalido en el tema {topic}")
                if not exercise.get("prompt") or not exercise.get("explanation"):
                    raise ValueError(f"Ejercicio incompleto en el tema {topic}")

    @staticmethod
    def _normalise(value: str) -> str:
        value = unicodedata.normalize("NFKD", value)
        value = "".join(char for char in value if not unicodedata.combining(char))
        return re.sub(r"\s+", " ", value.casefold()).strip()

    def get_diagnosis_questions(self) -> list[dict[str, Any]]:
        """Devuelve solo texto y opciones; nunca pesos ni rutas internas."""
        return [
            {
                "id": question["id"],
                "prompt": question["prompt"],
                "options": [
                    {"id": option["id"], "label": option["label"]}
                    for option in question["options"]
                ],
            }
            for question in self.curriculum["diagnosis"]["questions"]
        ]

    def diagnose(self, answers: Mapping[str, str]) -> DiagnosisResult:
        """Propone una ruta a partir de respuestas validas, sin guardarlas."""
        scores = {path_id: 0 for path_id in self.path_order}
        rationales: list[str] = []
        valid = 0
        for question in self.curriculum["diagnosis"]["questions"]:
            option_id = answers.get(question["id"])
            if not option_id:
                continue
            option = next((o for o in question["options"] if o["id"] == option_id), None)
            if option is None:
                continue
            valid += 1
            for path_id, weight in option.get("weights", {}).items():
                scores[path_id] += int(weight)
            rationale = option.get("rationale")
            if rationale and rationale not in rationales:
                rationales.append(rationale)
        if valid == 0:
            raise ValueError("No se recibieron respuestas validas para el diagnostico.")
        # Desempate determinista por el orden declarado en el curriculo.
        path_id = max(self.path_order, key=lambda key: scores[key])
        explanation = " ".join(rationales)
        explanation += (
            f" Puedes elegir libremente cualquier otra ruta; esta es solo una sugerencia "
            f"basada en {valid} respuesta(s), sin datos personales ni ejecucion de comandos."
        )
        return DiagnosisResult(
            path_id=path_id,
            title=str(self.curriculum["paths"][path_id]["title"]),
            scores=scores,
            explanation=explanation,
        )

    def get_completed_topics(self) -> list[str]:
        return self.store.get_completed_topics()

    def get_path(self, path_id: str) -> dict[str, Any]:
        if path_id not in self.curriculum["paths"]:
            raise KeyError(f"Ruta desconocida: {path_id}")
        definition = self.curriculum["paths"][path_id]
        completed_topics = set(self.get_completed_topics())
        lessons = [
            {
                "index": index,
                "topic": lesson["topic"],
                "completed": lesson["topic"] in completed_topics,
                "question": lesson["exercise"]["prompt"],
            }
            for index, lesson in enumerate(definition["lessons"])
        ]
        done = sum(1 for lesson in lessons if lesson["completed"])
        return {
            "id": path_id,
            "title": definition["title"],
            "lessons": lessons,
            "completed": done,
            "total": len(lessons),
            "percent": round(100 * done / len(lessons)),
        }

    def list_paths(self) -> list[dict[str, Any]]:
        return [self.get_path(path_id) for path_id in self.path_order]

    def next_lesson(self, path_id: str) -> int | None:
        path = self.get_path(path_id)
        for lesson in path["lessons"]:
            if not lesson["completed"]:
                return int(lesson["index"])
        return None

    def get_lesson(self, path_id: str, index: int) -> dict[str, Any]:
        if path_id not in self.curriculum["paths"]:
            raise KeyError(f"Ruta desconocida: {path_id}")
        lessons = self.curriculum["paths"][path_id]["lessons"]
        if not isinstance(index, int) or not 0 <= index < len(lessons):
            raise IndexError(f"Leccion fuera de rango: {index}")
        lesson = lessons[index]
        topic = lesson["topic"]
        exercise = lesson["exercise"]
        response = self.engine.process_query(topic, self.store.get_language())
        return {
            "path_id": path_id,
            "index": index,
            "total": len(lessons),
            "topic": topic,
            "title": topic.replace("_", " ").title(),
            "completed": topic in set(self.get_completed_topics()),
            "explanation": response.get("explanation", ""),
            "steps": response.get("steps") or [],
            "security_tips": response.get("security_tips") or [],
            "exercise": {
                "prompt": exercise["prompt"],
                "options": list(exercise["options"]),
            },
        }

    def check_exercise(
        self, path_id: str, index: int, answer: str | int
    ) -> dict[str, Any]:
        """Corrige de forma determinista; solo marca progreso si acierta."""
        lesson = self.get_lesson(path_id, index)
        raw = self.curriculum["paths"][path_id]["lessons"][index]["exercise"]
        options: list[str] = raw["options"]
        correct_index: int = raw["correct"]

        chosen_index: int | None = None
        if isinstance(answer, int):
            chosen_index = answer
        else:
            text = str(answer).strip()
            if text.isdecimal():
                candidate = int(text) - 1  # La interfaz muestra opciones 1..N.
                if 0 <= candidate < len(options):
                    chosen_index = candidate
            if chosen_index is None:
                target = self._normalise(text)
                for position, option in enumerate(options):
                    if self._normalise(option) == target:
                        chosen_index = position
                        break

        correct = chosen_index == correct_index
        progress: Progress | None = None
        if correct:
            progress = self.store.complete_topic(lesson["topic"])
        return {
            "correct": correct,
            "explanation": raw["explanation"],
            "correct_answer": options[correct_index],
            "answer_index": chosen_index,
            "progress": progress,
        }

    @staticmethod
    def format_progress_bar(completed: int, total: int, width: int = 10) -> str:
        if total <= 0:
            return "·" * width
        filled = round(width * min(max(completed, 0), total) / total)
        return "█" * filled + "░" * (width - filled)

    def export_notes(
        self, path_id: str | None = None, include_history: bool = False
    ) -> str:
        """Genera apuntes Markdown desde la KB y el progreso local, sin envio."""
        completed_topics = self.get_completed_topics()
        paths = [self.get_path(path_id)] if path_id else self.list_paths()
        now = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
        lines = [
            "# Mis apuntes de MentorAI",
            "",
            f"Generados localmente el {now}. Sin envio a la nube ni ejecucion de comandos.",
            "",
            "## Progreso por ruta",
            "",
        ]
        for path in paths:
            bar = self.format_progress_bar(path["completed"], path["total"])
            lines.append(
                f"- {path['title']}: {path['completed']}/{path['total']} "
                f"[{bar}] ({path['percent']}%)"
            )
        lines.extend(["", "## Temas entendidos", ""])
        if not completed_topics:
            lines.append("Todavia no has marcado ningun tema como entendido.")
        for topic_key in completed_topics:
            data = self.engine.knowledge_base.get(topic_key)
            if not data:
                continue
            lines.append(f"### {topic_key.replace('_', ' ').title()}")
            lines.append("")
            lines.append(str(data.get("explanation", "")).strip())
            steps = [str(step) for step in data.get("steps", []) if step is not None]
            if steps:
                lines.append("")
                lines.extend(f"{i}. {step}" for i, step in enumerate(steps, 1))
            tips = [str(tip) for tip in data.get("security_tips", []) if tip is not None]
            if tips:
                lines.append("")
                lines.extend(f"- Seguridad: {tip}" for tip in tips)
            lines.append("")
        if include_history:
            lines.extend(["## Consultas locales (redactadas)", ""])
            for item in self.store.get_history(limit=25):
                question = self.engine.redact_sensitive_data(item.question)
                lines.append(f"- {item.topic}: {question}")
            lines.append("")
        return "\n".join(lines).rstrip() + "\n"

    def write_notes(self, destination: str | Path, **kwargs: Any) -> Path:
        """Escribe los apuntes en la ruta que la persona usuaria decida."""
        target = Path(destination)
        target.write_text(self.export_notes(**kwargs), encoding="utf-8")
        return target
