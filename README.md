# Krewire Python Libraries (`krewire`)

> Layer 5 **Krewire Libraries** — zero-dependency Python `>= 3.11` package (`dependencies = []`) mirroring `go/`'s 18-module architecture, MIT licensed.

## Modules (18 packages)

| Module | Path | Description |
|---|---|---|
| `ai` | `ai/` | Agent bridge payload builders |
| `app` | `app/` | Composite application lifecycle container |
| `async` | `async/` | Retry helpers and feature flags (import via `importlib.import_module("async")`) |
| `cache` | `cache/` | In-memory TTL cache store |
| `config` | `config/` | Typed config loader (`defaults < overrides < env`) |
| `core` | `core/` | Bridge, config secret expansion, env, errors, logger, HTTP/MCP/security helpers |
| `data` | `data/` | In-memory repository contract |
| `infra` | `infra/` | Declarative state drift diff |
| `mcp` | `mcp/` | MCP client re-exports |
| `messaging` | `messaging/` | In-process event bus |
| `observability` | `observability/` | Health probe registry and metric counters |
| `runtime` | `runtime/` | Topological workgraph DAG planner |
| `security` | `security/` | Path traversal and SSRF check re-exports |
| `testing` | `testing/` | Deterministic fake clock |
| `tui` | `tui/` | ANSI stripping helpers |
| `ui` | `ui/` | Safe HTML escaping and element rendering |
| `util` | `util/` | Slug, pagination, and currency helpers |
| `web` | `web/` | Request adapter and WSGI bridge middleware |

## Test

```bash
python3 -m unittest discover -s tests -v
```

## Documentation

- [docs/index.md](docs/index.md) — Documentation hub
- [docs/getting-started.md](docs/getting-started.md) — Quick start
- [docs/modules/index.md](docs/modules/index.md) — Module reference
