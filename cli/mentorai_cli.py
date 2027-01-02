"""CLI de respaldo de MentorAI.

Comparte exactamente el mismo motor offline y el mismo almacén local que la
interfaz Windows. No ejecuta comandos ni realiza acciones externas.
"""

from __future__ import annotations

import sys
from pathlib import Path

APP_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP_ROOT))

from core.assistant_engine import AssistantEngine
from core.learning_flow import LearningFlow
from core.local_store import LocalStore


class MentorAIApp:
    def __init__(self):
        self.engine = AssistantEngine(APP_ROOT / "knowledge_base")
        self.store = LocalStore()
        self.flow = LearningFlow(self.engine, self.store)
        self.language = self.store.get_language()
        self.running = True

    @staticmethod
    def clear_screen() -> None:
        """Limpia la pantalla sin invocar un shell (coherente con 'no ejecuta comandos')."""
        if sys.stdout.isatty():
            sys.stdout.write("\033[2J\033[H")
            sys.stdout.flush()

    def print_header(self) -> None:
        print("\n" + "=" * 68)
        print("MENTORAI — profesor local de informática")
        print("Procesamiento local · no ejecuta comandos · sin telemetría")
        print("=" * 68 + "\n")

    def show_main_menu(self) -> str:
        self.clear_screen()
        self.print_header()
        print("1. Hacer una pregunta")
        print("2. Ver temas disponibles")
        print("3. Ver mi progreso")
        print("4. Ver historial local")
        print("5. Ver privacidad")
        print("6. Cambiar idioma")
        print("7. Borrar datos locales")
        print("8. Rutas de aprendizaje")
        print("9. Salir\n")
        return input("Selecciona una opción: ").strip()

    def ask_question(self) -> None:
        self.clear_screen()
        self.print_header()
        question = input("Pregunta (o 'volver'): ").strip()
        if not question or question.casefold() == "volver":
            return
        response = self.engine.process_query(question, self.language)
        if response.get("status") != "success":
            print(f"\nNo se pudo procesar: {response.get('message', 'error')}")
            input("\nPulsa Enter para continuar…")
            return
        body = self.format_response(response)
        print("\n" + body)
        self.store.record_query(
            response.get("original_query", ""), body, response.get("topic", "General")
        )
        if response.get("matched_term"):
            prompt = "\n¿Marcar este tema como entendido? (s/N): "
            completed = input(prompt).strip().casefold()
            if completed == "s":
                self.store.complete_topic(str(response["matched_term"]))
        input("\nPulsa Enter para continuar…")

    @staticmethod
    def format_response(response: dict) -> str:
        lines = [
            "RESPUESTA",
            "",
            str(response.get("explanation", "Sin explicación.")),
            "",
        ]
        steps = response.get("steps") or []
        if steps:
            lines.extend(["PASOS", ""])
            lines.extend(f"{i}. {step}" for i, step in enumerate(steps, 1))
            lines.append("")
        tips = response.get("security_tips") or []
        if tips:
            lines.extend(["SEGURIDAD", ""])
            lines.extend(f"- {tip}" for tip in tips)
        return "\n".join(lines)

    def show_topics(self) -> None:
        self.clear_screen()
        self.print_header()
        for topic in self.engine.search_topics():
            print(f"- {topic['label']} ({topic['category']})")
        input("\nPulsa Enter para continuar…")

    def show_learning_paths(self) -> None:
        """Flujo guiado: diagnostico, lecciones, ejercicios, progreso y apuntes."""
        actions = {
            "1": self.run_diagnosis,
            "2": self.show_path_progress,
            "3": self.continue_next_lesson,
            "4": self.choose_lesson,
            "5": self.export_notes_cli,
        }
        while True:
            self.clear_screen()
            self.print_header()
            print("RUTAS DE APRENDIZAJE GUIADAS")
            message = (
                "Todo ocurre en local: no se ejecutan comandos "
                "ni se piden datos personales.\n"
            )
            print(message)
            print("1. Diagnóstico y ruta recomendada")
            print("2. Ver rutas y progreso")
            print("3. Continuar siguiente lección pendiente")
            print("4. Elegir lección de una ruta")
            print("5. Exportar apuntes a un archivo")
            print("6. Volver al menú principal\n")
            choice = input("Selecciona una opción: ").strip()
            if choice == "6":
                return
            if choice in actions:
                actions[choice]()

    @staticmethod
    def _select_path(flow: LearningFlow) -> str | None:
        paths = flow.list_paths()
        print("\nRUTAS DISPONIBLES")
        for index, path in enumerate(paths, 1):
            bar = LearningFlow.format_progress_bar(path["completed"], path["total"])
            print(
                f"{index}. {path['title']} — {path['completed']}/{path['total']} "
                f"[{bar}] ({path['percent']}%)"
            )
        value = input("\nSelecciona una ruta (Enter para volver): ").strip()
        if value.isdecimal() and 1 <= int(value) <= len(paths):
            return str(paths[int(value) - 1]["id"])
        return None

    def run_diagnosis(self) -> None:
        questions = self.flow.get_diagnosis_questions()
        print("\nDIAGNÓSTICO DE PARTIDA\n" + self.flow.curriculum["diagnosis"]["intro"])
        answers: dict[str, str] = {}
        for question in questions:
            print("\n" + question["prompt"])
            for index, option in enumerate(question["options"], 1):
                print(f"  {index}. {option['label']}")
            value = input("Tu elección (1-4, Enter para omitir): ").strip()
            if value.isdecimal() and 1 <= int(value) <= len(question["options"]):
                answers[question["id"]] = question["options"][int(value) - 1]["id"]
        if not answers:
            print("\nNo se registraron respuestas; no se propone ninguna ruta.")
            input("\nPulsa Enter para continuar…")
            return
        result = self.flow.diagnose(answers)
        print(f"\nRUTA RECOMENDADA: {result.title}")
        print(result.explanation)
        prompt = "\n¿Abrir la primera lección pendiente? (s/N): "
        start = input(prompt).strip().casefold()
        if start == "s":
            index = self.flow.next_lesson(result.path_id)
            self.run_lesson(result.path_id, 0 if index is None else index)

    def show_path_progress(self) -> None:
        path_id = self._select_path(self.flow)
        if not path_id:
            return
        path = self.flow.get_path(path_id)
        print(f"\n{path['title']} — {path['completed']}/{path['total']}")
        for lesson in path["lessons"]:
            mark = "✓" if lesson["completed"] else "·"
            print(f"  {mark} {lesson['index'] + 1}. {lesson['topic']}")
        input("\nPulsa Enter para continuar…")

    def continue_next_lesson(self) -> None:
        path_id = self._select_path(self.flow)
        if not path_id:
            return
        index = self.flow.next_lesson(path_id)
        if index is None:
            print("\nEsta ruta está completa. ¡Buen trabajo!")
            input("\nPulsa Enter para continuar…")
            return
        self.run_lesson(path_id, index)

    def choose_lesson(self) -> None:
        path_id = self._select_path(self.flow)
        if not path_id:
            return
        path = self.flow.get_path(path_id)
        print("\nLECCIONES")
        for lesson in path["lessons"]:
            mark = "✓" if lesson["completed"] else "·"
            print(f"  {mark} {lesson['index'] + 1}. {lesson['topic']}")
        value = input("\nSelecciona una lección (Enter para volver): ").strip()
        if value.isdecimal() and 1 <= int(value) <= path["total"]:
            self.run_lesson(path_id, int(value) - 1)

    def run_lesson(self, path_id: str, index: int) -> None:
        current = index
        while True:
            lesson = self.flow.get_lesson(path_id, current)
            print(f"\nLECCIÓN {current + 1}/{lesson['total']} · {lesson['title']}")
            print("\n" + lesson["explanation"])
            if lesson["steps"]:
                print("\nPASOS (para leer; MentorAI no los ejecuta)")
                for number, step in enumerate(lesson["steps"], 1):
                    print(f"  {number}. {step}")
            if lesson["security_tips"]:
                print("\nSEGURIDAD")
                for tip in lesson["security_tips"]:
                    print(f"  - {tip}")
            print("\nCOMPROBACIÓN DE COMPRENSIÓN")
            print(lesson["exercise"]["prompt"])
            for number, option in enumerate(lesson["exercise"]["options"], 1):
                print(f"  {number}. {option}")
            prompt = "\nTu respuesta (número o texto, 'salir' para volver): "
            value = input(prompt).strip()
            if value.casefold() in ("salir", "volver", ""):
                return
            result = self.flow.check_exercise(path_id, current, value)
            if result["correct"]:
                print("\n✓ Correcto. " + result["explanation"])
                progress = result["progress"]
                if progress:
                    print(
                        f"  Progreso local: nivel {progress.level}, "
                        f"{progress.topics_completed} tema(s) entendido(s)."
                    )
            else:
                print("\n✗ Todavía no. " + result["explanation"])
                print(f"  Respuesta correcta: {result['correct_answer']}")
            following = self.flow.next_lesson(path_id)
            if following is None:
                print("\nHas completado todas las lecciones de esta ruta.")
                input("\nPulsa Enter para continuar…")
                return
            prompt = "\n¿Continuar con la siguiente lección? (s/N): "
            more = input(prompt).strip().casefold()
            if more != "s":
                return
            current = following

    def export_notes_cli(self) -> None:
        path_id = None
        choice = input("\n¿Exportar solo una ruta? (s/N): ").strip().casefold()
        if choice == "s":
            path_id = self._select_path(self.flow)
            if not path_id:
                return
        prompt = "¿Incluir consultas locales redactadas? (s/N): "
        include_history = input(prompt).strip().casefold() == "s"
        filename = input("Archivo de destino [apuntes_mentorai.md]: ").strip()
        destination = Path(filename or "apuntes_mentorai.md")
        try:
            written = self.flow.write_notes(
                destination, path_id=path_id, include_history=include_history
            )
        except OSError as exc:
            print(f"\nNo se pudieron escribir los apuntes: {exc}")
        else:
            print(f"\nApuntes guardados en: {written.resolve()}")
        input("\nPulsa Enter para continuar…")

    def show_progress(self) -> None:
        progress = self.store.get_progress()
        print(
            f"\nNivel {progress.level}\nPuntos: {progress.points}\n"
            f"Experiencia: {progress.experience}\nTemas completados: {progress.topics_completed}"
        )
        input("\nPulsa Enter para continuar…")

    def show_history(self) -> None:
        history = self.store.get_history(10)
        if not history:
            print("\nNo hay historial local.")
        else:
            print("\nHISTORIAL LOCAL")
            for item in history:
                print(f"\n[{item.created_at}] {item.topic}\n{item.question}")
        input("\nPulsa Enter para continuar…")

    def show_privacy(self) -> None:
        report = self.store.export_privacy_summary()
        print("\nPRIVACIDAD")
        print(f"Base local: {report['database']}")
        print(f"Cifrado: {report['security']['encryption']}")
        print(f"Protección de clave: {report['security']['key_protection']}")
        print("Professor Mode: solo bajo activación explícita.")
        input("\nPulsa Enter para continuar…")

    def change_language(self) -> None:
        print("\n1. Español\n2. English\n3. Português\n4. Català")
        value = input("Idioma: ").strip()
        language = {"1": "es", "2": "en", "3": "pt", "4": "ca"}.get(value)
        if language:
            self.language = language
            self.store.set_language(language)

    def clear_local_data(self) -> None:
        prompt = "Escribe BORRAR para eliminar historial, progreso y clave: "
        confirmation = input(prompt)
        if confirmation == "BORRAR":
            self.store.delete_all()
            self.store.reset_profile()
            self.language = "es"
            print("Datos locales eliminados.")
        else:
            print("Operación cancelada.")
        input("\nPulsa Enter para continuar…")

    def run(self) -> None:
        actions = {
            "1": self.ask_question,
            "2": self.show_topics,
            "3": self.show_progress,
            "4": self.show_history,
            "5": self.show_privacy,
            "6": self.change_language,
            "7": self.clear_local_data,
            "8": self.show_learning_paths,
        }
        while self.running:
            choice = self.show_main_menu()
            if choice == "9":
                self.running = False
            elif choice in actions:
                actions[choice]()


def main() -> int:
    MentorAIApp().run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
