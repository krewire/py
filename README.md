# Krewire Python Libraries (`krewire`)

> Layer 5 **Krewire Libraries** — zero-dependency Python `>= 3.11` package (`dependencies = []`), MIT licensed.

## Modules

| Module | File | Purpose |
|---|---|---|
| `krewire.errors` | `krewire/errors.py` | Structured error types |
| `krewire.env` | `krewire/env.py` | Environment parsing and `${env:NAME}` resolution |
| `krewire.log` | `krewire/log.py` | Structured logging |
| `krewire.security` | `krewire/security.py` | Path traversal and URL security guards |

## Installation

```bash
pip install --index-url https://pkg.krewire.com/py/simple/ krewire
```

## Test

```bash
python3 -m unittest discover -s tests
```

## Documentation

- [docs/index.md](docs/index.md) — Documentation hub
- [docs/getting-started.md](docs/getting-started.md) — Quick start
- [docs/modules/index.md](docs/modules/index.md) — Module reference
