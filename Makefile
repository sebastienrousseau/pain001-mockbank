# SPDX-License-Identifier: Apache-2.0 OR MIT
.PHONY: check lint type complexity test sec docs docs-site linkcheck versions api-check deps man completions sbom reproducible demo clean

check: lint type complexity test docs docs-site linkcheck versions api-check deps

lint:
	poetry run ruff check pain001_mockbank tests scripts fuzz examples
	poetry run ruff format --check pain001_mockbank tests scripts fuzz examples
	poetry run ruff check --extend-select D pain001_mockbank examples

type:
	poetry run mypy pain001_mockbank

complexity:
	poetry run python scripts/check_complexity.py

test:
	poetry run pytest

sec:
	poetry run bandit -q -r pain001_mockbank
	poetry run pip-audit --progress-spinner off
	# The hash-pinned tool sets the Dockerfile and the fuzz and docs-lint
	# jobs install are audited too, not only the Poetry lock.
	for f in requirements/*.txt; do \
	  echo "== $$f"; \
	  poetry run pip-audit --progress-spinner off --require-hashes \
	    --disable-pip -r "$$f" || exit 1; \
	done

docs:
	poetry run python scripts/render_readme.py --check

docs-site:
	python3 scripts/build_docs.py --strict

linkcheck:
	python3 scripts/check_links.py

versions:
	python3 scripts/verify_versions.py
	python3 scripts/release_notes.py check

api-check:
	python3 scripts/check_api.py

deps:
	python3 scripts/check_dependencies.py

# Build-time generated roff manpage and shell completions from _parser().
man:
	python3 scripts/generate_cli_assets.py

completions:
	python3 scripts/generate_cli_assets.py

sbom:
	python3 scripts/generate_sbom.py

reproducible:
	python3 scripts/check_reproducible.py

# Re-render the README demo (.github/demo.gif) from .github/demo.tape.
demo:
	@command -v vhs >/dev/null || { echo "install vhs: https://github.com/charmbracelet/vhs" >&2; exit 1; }
	PATH="$$(poetry env info -p)/bin:$$PATH" vhs .github/demo.tape

clean:
	rm -rf build/ dist/ site/ htmlcov/
