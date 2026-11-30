.PHONY: sync lint format typecheck test check pre-commit clean

sync:
	uv sync

lint:
	uv run ruff check .

format:
	uv run ruff format .
	uv run ruff check --fix .

typecheck:
	uv run pyright

test:
	uv run pytest -v

check: lint typecheck test

pre-commit:
	uv run pre-commit install

clean:
	uv run python -c "import pathlib, shutil; [shutil.rmtree(p, ignore_errors=True) if p.is_dir() else p.unlink(missing_ok=True) for p in map(pathlib.Path, ['.pytest_cache', '.ruff_cache', '.mypy_cache', 'htmlcov', '.coverage'])]"
