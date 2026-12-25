import os


def load_config(defaults: dict, overrides: dict | None = None, env: dict | None = None, prefix: str = "KRW_") -> dict:
    source = os.environ if env is None else env
    out = dict(defaults)
    if overrides:
        out.update(overrides)
    for key, default in defaults.items():
        raw = source.get(f"{prefix}{key.upper()}", "")
        if raw == "":
            continue
        if isinstance(default, bool):
            out[key] = raw.lower() in {"1", "true", "yes"}
        elif isinstance(default, int):
            out[key] = int(raw)
        else:
            out[key] = raw
    return out
