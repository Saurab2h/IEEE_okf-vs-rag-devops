VENV_PYTHON = PYTHONPATH=. .venv/bin/python
VENV_PYTEST = PYTHONPATH=. .venv/bin/pytest

.PHONY: all test smoke lint clean paper-assets

all: test smoke

smoke:
	$(VENV_PYTHON) src/arms/smoke_test.py

test:
	$(VENV_PYTEST) tests/

lint:
	$(VENV_PYTHON) -m py_compile src/arms/*.py src/ledger/*.py src/analysis/*.py src/corpus/*.py tests/*.py
	@echo "All Python source files passed syntax verification."

clean:
	rm -rf __pycache__ src/*/__pycache__ tests/__pycache__ .pytest_cache
	@echo "Cleaned cache artifacts."

paper-assets:
	@echo "Paper assets generation will be enabled after experimental runs."
