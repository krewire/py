# Krewire Python Libraries (`krewire`)

> Layer 5 **Krewire Libraries** — zero-dependency Python `>= 3.11` package (`dependencies = []`), MIT licensed.

## Modules

| Module | File | Purpose |
|---|---|---|
| `core.config` | `core/config.py` | Recursive `${env:NAME}` configuration secret expansion |
| `core.errors` | `core/errors.py` | Structured error types |
| `core.env` | `core/env.py` | Environment parsing and `${env:NAME}` resolution |
| `core.log` | `core/log.py` | Structured logging |
| `core.security` | `core/security.py` | Path traversal and URL security guards |
| `core.validation` | `core/validation.py` | Field and range validation utilities |
| `core.web` | `core/web.py` | Typed JSON HTTP client with SSRF protection |
| `core.mcp` | `core/mcp.py` | JSON-RPC 2.0 MCP client |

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
