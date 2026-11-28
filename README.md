# django-quiz

Quiz platform with question bank, auto-grading and leaderboard.

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.0-092E20.svg)](https://www.djangoproject.com/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![mypy strict](https://img.shields.io/badge/mypy-strict-blue.svg)](http://mypy.readthedocs.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Features

- Quiz creation with multiple questions
- Multiple-choice answers with auto-grading
- Score tracking per attempt
- Leaderboard per quiz
- Django admin for content management
- 100% typed, mypy strict, ruff lint + format
- pytest with coverage gate

## Quickstart

```bash
# Clone
git clone https://github.com/dblzroch/django-quiz.git
cd django-quiz

# Install deps
uv sync --dev

# Copy env example
cp .env.example .env
# Edit .env with your own SECRET_KEY

# Run migrations
uv run python manage.py migrate

# Create superuser (optional)
uv run python manage.py createsuperuser

# Start server
uv run python manage.py runserver

# Run tests
uv run pytest
```

## Tech Stack

- **Framework:** Django 5.x
- **Database:** SQLite
- **Testing:** pytest, pytest-django, coverage
- **Lint/Format:** ruff
- **Types:** mypy strict

## Project Standards

- Python 3.12+
- `uv` with `[dependency-groups]` (PEP 735)
- `ruff check` + `ruff format`
- `mypy strict`
- `pytest` with coverage ≥ 80%
- CI on GitHub Actions
- `.env.example` committed, never `.env`
- Conventional Commits
- README in English
- MIT License, 2026, Diego (dblzroch)

## License

MIT License — see [LICENSE](LICENSE).
