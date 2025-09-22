PY ?= python3.12
VENV := .venv
PYBIN := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

.PHONY: install run clean

install: $(PYBIN)
	@$(PIP) install --upgrade pip
	@$(PIP) install -r requirements.txt
	@echo "Ready."

$(PYBIN):
	@$(PY) -m venv $(VENV)

run: install
	@echo "Running Sudoku..."
	@$(PYBIN) sudoku.py

test:
	python3 -m unittest discover -s tests

clean:
	@find . -type f -name "*.pyc" -delete
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	@rm -rf $(VENV)
	@echo "Cleaned."
