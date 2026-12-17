"""Typed environment reader and ${env:NAME} secret reference resolver."""

import os
import re
from collections.abc import Mapping

from krewire.errors import ErrorCode, KrewireError

_ENV_REF = re.compile(r"\$\{env:([A-Za-z_][A-Za-z0-9_]*)\}")


def get_env(
    key: str,
    default: str | None = None,
    source: Mapping[str, str] | None = None,
) -> str | None:
    env = source if source is not None else os.environ
    val = env.get(key)
    return val if val else default


def require_env(key: str, source: Mapping[str, str] | None = None) -> str:
    val = get_env(key, None, source)
    if val is None:
        raise KrewireError(ErrorCode.INVALID_ARGUMENT, f"missing required environment variable: {key}")
    return val


def resolve_secret_refs(text: str, source: Mapping[str, str] | None = None) -> str:
    def _repl(match: re.Match[str]) -> str:
        name = match.group(1)
        val = get_env(name, None, source)
        if val is None:
            raise KrewireError(ErrorCode.INVALID_ARGUMENT, f"unresolved secret reference: {name}")
        return val

    return _ENV_REF.sub(_repl, text)
