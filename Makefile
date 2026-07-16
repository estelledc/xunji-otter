PYTHON ?= python3

.PHONY: check extras validate test public-scan serve

check: validate test public-scan

extras:
	$(PYTHON) scripts/build_extras.py

validate:
	$(PYTHON) scripts/validate_pet.py

test:
	$(PYTHON) -m pytest -q

public-scan:
	$(PYTHON) scripts/public_scan.py

serve:
	$(PYTHON) -m http.server 8000
