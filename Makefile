.PHONY: install test lint format migrate run superuser

install:
	uv sync --dev

test:
	uv run pytest

lint:
	uv run ruff check
	uv run ruff format --check
	uv run mypy .

format:
	uv run ruff format
	uv run ruff check --fix

migrate:
	uv run python manage.py migrate

superuser:
	uv run python manage.py createsuperuser

run:
	uv run python manage.py runserver
