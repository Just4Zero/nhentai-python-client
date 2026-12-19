.PHONY: format check

format:
	uv run ruff check --fix
	uv run ruff format

check:
	uv run ruff format --check
	uv run ruff check
	uv run mypy
	uv run pytest

datamodel-codegen:
	uv run datamodel-codegen

codegen: datamodel-codegen format check
