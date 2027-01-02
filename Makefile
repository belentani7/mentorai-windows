# repo-forge:tareas
.PHONY: doctor test smoke validate quality check all

doctor:
	python scripts/doctor.py

validate:
	python tools/validate_repository.py

test:
	python -m pytest

smoke:
	python tests/smoke_runtime.py

quality:
	ruff check core/learning_flow.py core/local_store.py core/assistant_engine.py cli/mentorai_cli.py tests/unit/test_learning_flow.py tests/unit/test_engine_and_cli_quality.py scripts/preview_server.py scripts/check_web_surfaces.py
	mypy --ignore-missing-imports core/learning_flow.py core/local_store.py core/assistant_engine.py
	python scripts/check_web_surfaces.py

check: doctor validate test smoke quality

all: check
