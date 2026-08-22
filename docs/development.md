# Development Guide

## Python

Use Python 3.12 or newer.

## Environment Setup

```bash
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

## Dependencies

Install the project with development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Environment Variables

Copy the example file and fill in local values:

```bash
cp .env.example .env
```

The project is prepared for:

```text
REBRICKABLE_API_KEY
```

Do not commit real secrets. Importing the package does not require this key.

## Checks

Run tests:

```bash
pytest
```

Run linting:

```bash
ruff check .
```

Check formatting:

```bash
ruff format --check .
```

Format code:

```bash
ruff format .
```

Run type checking:

```bash
mypy src
```

## CI Expectations

GitHub Actions should run the same core checks:

- Ruff lint
- Ruff formatting check
- mypy
- pytest
