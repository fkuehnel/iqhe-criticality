PYTHON ?= python3

.PHONY: all check figures pdf
all: check pdf

check:
	$(PYTHON) -B checks/moments.py
	$(PYTHON) -B checks/mixed.py
	$(PYTHON) -B checks/drift.py
	$(PYTHON) -B checks/rise.py
	$(PYTHON) -B checks/work.py
	$(PYTHON) -B checks/localization.py

figures:
	$(PYTHON) -B typeset/figures.py

pdf: figures
	$(PYTHON) -B typeset/build.py
