"""Smoke test headless de la ventana PyQt5 de MentorAI."""

from __future__ import annotations

import os
import sys
import tempfile
from time import monotonic
from unittest.mock import patch
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from PyQt5.QtWidgets import QApplication
from PyQt5.QtTest import QTest
from PyQt5.QtCore import Qt

from ui.mentorai_windows_ui import MentorAIWindow


def main() -> int:
    app = QApplication.instance() or QApplication([])
    with tempfile.TemporaryDirectory() as profile:
        with patch.object(
            MentorAIWindow, "_data_directory", return_value=Path(profile)
        ):
            window = MentorAIWindow()
        window.resize(960, 640)
        window.show()
        assert window.windowTitle().startswith("MentorAI")
        assert window.topics_list.count() >= 35
        assert window.screen_orchestrator is not None
        window.input_field.setText("git clone")
        QTest.keyClick(window.input_field, Qt.Key_Return)
        deadline = monotonic() + 10
        while window.worker is not None and monotonic() < deadline:
            QTest.qWait(20)
        assert window.worker is None, "Query worker did not finish"
        assert window.last_response["matched_term"] == "git clone"
        assert window.input_field.isEnabled()
        assert window.send_button.isEnabled()
        assert window.complete_button.isVisible()
        assert window.store.get_progress().points == 10
        window.close()
        app.processEvents()
    print("UI SMOKE PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
