# Krewire Python (`krewire/py`)

> **Modular, zero-dependency Python libraries for the Krewire polyglot SDLC ecosystem.**

## Modules
- `krewire.errors`: `KrewireError` and `ErrorCode`
- `krewire.env`: `get_env`, `require_env`, `resolve_secret_refs`
- `krewire.log`: Structured JSON `Logger`
- `krewire.security`: `safe_path` and `safe_url`

## Quality Gates
```bash
python3 -m unittest discover -s tests
```
