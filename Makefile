PYTHON ?= python3

.PHONY: check extras site validate test public-scan serve

check: validate test public-scan

extras:
	$(PYTHON) scripts/build_extras.py

site:
	$(PYTHON) scripts/build_site.py

validate:
	$(PYTHON) scripts/validate_pet.py

test:
	$(PYTHON) -m pytest -q

public-scan:
	$(PYTHON) scripts/public_scan.py

serve: site
	$(PYTHON) -m http.server 8000 --directory .site
