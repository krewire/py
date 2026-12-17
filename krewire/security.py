"""Directory traversal guards and SSRF defenses."""

import ipaddress
from pathlib import Path
from urllib.parse import urlparse

from krewire.errors import ErrorCode, KrewireError

_PRIVATE_HOSTS = {"localhost", "127.0.0.1", "::1", "0.0.0.0", "169.254.169.254"}


def safe_path(root: str | Path, target: str | Path) -> Path:
    if not str(root) or "\x00" in str(target):
        raise KrewireError(ErrorCode.FORBIDDEN, "invalid path input")
    abs_root = Path(root).resolve()
    abs_target = (abs_root / target).resolve()
    try:
        abs_target.relative_to(abs_root)
    except ValueError as exc:
        raise KrewireError(ErrorCode.FORBIDDEN, f"path escapes root: {target}") from exc
    return abs_target


def is_private_host(hostname: str) -> bool:
    host = hostname.lower().strip("[]")
    if host in _PRIVATE_HOSTS or host.endswith(".local") or host.endswith(".internal"):
        return True
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
    except ValueError:
        return False


def safe_url(raw: str, *, allow_private: bool = False) -> str:
    parsed = urlparse(raw)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise KrewireError(ErrorCode.INVALID_ARGUMENT, f"invalid or disallowed URL: {raw}")
    if not allow_private and is_private_host(parsed.hostname):
        raise KrewireError(ErrorCode.FORBIDDEN, f"SSRF blocked for private host: {parsed.hostname}")
    return raw
