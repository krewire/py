"""Recursive ${env:NAME} configuration secret expansion."""

from collections.abc import Mapping
from typing import Any

from krewire.env import resolve_secret_refs


def expand_config_secrets(value: Any, source: Mapping[str, str] | None = None) -> Any:
    """Recursively expands `${env:NAME}` references inside string values."""
    if isinstance(value, str):
        return resolve_secret_refs(value, source)
    if isinstance(value, list):
        return [expand_config_secrets(item, source) for item in value]
    if isinstance(value, tuple):
        return tuple(expand_config_secrets(item, source) for item in value)
    if isinstance(value, dict):
        return {k: expand_config_secrets(v, source) for k, v in value.items()}
    return value
