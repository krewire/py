# Contributing to `krewire/py`

This repository contains the modular Python libraries for the Krewire ecosystem (`py/<module>/<submodule>/`).

## Rules

- Keep all stored code, comments, docs, and commit messages in **English**.
- Libraries must remain independent and must not depend on `krew` or product apps.
- Respect per-module `LICENSE` files under the root **MIT License (Open-Core Default)**.
- Target **Python >= 3.11** with one manifest (`pyproject.toml`) per module.
- Never hardcode secrets, URLs, or credentials.

## Workflow & Quality Gates

1. Use Conventional Commits (`<type>(<scope>): <description>`).
2. Run tests and checks for the touched module before pushing:
   ```bash
   pytest
   ```
3. Open a pull request against `main` with a clear summary and verification output.
