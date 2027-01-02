#!/usr/bin/env python3
"""Offline language and knowledge coverage contract, not a translation audit."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from core.assistant_engine import AssistantEngine


def main():
    engine = AssistantEngine(ROOT / "knowledge_base")
    cases = (
        ("es", "Qué es Python", "Todavía no tengo"),
        ("en", "What is Python", "I do not have"),
        ("pt", "O que é Python", "Ainda não tenho"),
        ("ca", "Què és Python", "Encara no tinc"),
    )
    for code, query, prefix in cases:
        known = engine.process_query(query, code)
        assert known["language"] == code
        assert known["matched_term"] == "python", known
        assert known["explanation"].strip()
        assert known["steps"]
        missing = engine.process_query("zzzxxyy-unknown-12345", code)
        assert missing["language"] == code
        assert missing["matched_term"] is None
        assert missing["explanation"].startswith(prefix), missing
        print(f"PASS {code}: known term and localized fallback")
    print("4/4 language contracts; educational text translation is not certified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
