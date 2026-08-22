# LEGO-AI-Rebuild

Generate original, physically buildable LEGO creations using only the pieces a
user already owns.

## Project Status

Experimental / early development.

The current focus is inventory retrieval and the earliest LEGO representation
work needed to support that inventory. This repository does not yet generate
models, validate LEGO geometry, render 3D scenes, or produce building
instructions.

## Core Principle

```text
AI proposes.
Algorithms verify.
```

AI may eventually help design structures, but deterministic software must
enforce physical constraints. Generated structures must not be considered valid
until inventory, connection, collision, connectivity, and structural checks pass.

## Intended Pipeline

```text
LEGO Set
   |
LEGO / Rebrickable Data
   |
Normalized Inventory
   |
User Request
   |
Design Specification
   |
Build Generator
   |
Inventory Validator
   |
Connection Validator
   |
Collision Validator
   |
Structural Validator
   |
3D Representation
   |
Instruction Generator
```

Most of this pipeline is future work. Sprint 0 only creates the project
foundation.

## MVP

The first meaningful MVP is a future milestone:

> Generate a simple original 20-50-piece vehicle from a supported inventory,
> verify inventory and physical constraints, and produce a machine-readable 3D
> representation.

That functionality is not implemented yet.

## Current Sprint

The initial milestone is:

```text
LEGO set number
    |
retrieve inventory
    |
normalize inventory
    |
display inventory
```

## Setup

Clone the repository:

```bash
git clone <repository-url>
cd LEGO-AI-Rebuild
```

Create and activate a virtual environment:

```bash
python -m venv .venv

# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -e ".[dev]"
```

Create a local environment file:

```bash
cp .env.example .env
```

Then set `REBRICKABLE_API_KEY` in `.env` when future Rebrickable API work needs
it. Do not commit real secrets.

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

Run type checking:

```bash
mypy src
```

## Repository Structure

```text
src/lego_ai_rebuild/     Python package
tests/                   pytest test suite
docs/                    architecture, roadmap, development notes
docs/sprints/            sprint planning notes
examples/                future runnable examples
.github/                 CI, issue templates, PR template
```

## Roadmap

See [docs/roadmap.md](docs/roadmap.md).

## License

This project is released under the [MIT License](LICENSE).
