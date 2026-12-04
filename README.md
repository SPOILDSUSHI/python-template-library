# Python Library Template

Modern generic Python library template powered by `uv`, Ruff, Mypy, pytest, and `pip-audit`.

## Prerequisites

Install [`uv`](https://docs.astral.sh/uv/getting-started/installation/):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Quick Start

1. **Create a repository from this template** and clone it locally.
2. **Customize project metadata** in `pyproject.toml` (`name`, `description`, `authors`, and `[tool.hatch.build.targets.wheel]` / `[tool.coverage.run]` if renaming `src/my_library`).
3. **Rename the starter package** directory `src/my_library/` to match your library's import name and update imports in `tests/`.
4. **Sync Python and dependencies** (`uv` reads `.python-version` and installs Python 3.12 + all locked dependencies into `.venv`):

   ```bash
   uv sync
   ```

5. **Install pre-commit hooks:**

   ```bash
   uv run pre-commit install
   ```

## Project Structure

```text
├── pyproject.toml        # Package metadata, dependencies, and tool configuration
├── src/
│   └── my_library/
│       ├── __init__.py   # Public package exports
│       ├── core.py       # Library modules
│       └── py.typed      # PEP 561 type information marker
└── tests/
    ├── conftest.py       # Shared pytest fixtures
    └── test_core.py      # Unit tests
```

## Example Usage

```python
from my_library import greet

print(greet())  # Hello, World!
print(greet("Ada"))  # Hello, Ada!
```

## Common Development Commands

```bash
# Run tests with branch coverage
uv run pytest --cov --cov-report=term-missing

# Lint (and optionally auto-fix)
uv run ruff check .
uv run ruff check --fix .

# Format check / format
uv run ruff format --check .
uv run ruff format .

# Static type checking
uv run mypy src tests

# Dependency vulnerability audit
uv run pip-audit

# Build wheel and source distribution
uv build
```

## Adding Dependencies

```bash
uv add <package>         # runtime dependency
uv add --dev <package>   # development dependency
```
