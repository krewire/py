"""Zero-dependency field validation utilities."""

from krewire.errors import ErrorCode, KrewireError


def require_non_empty(field: str, value: str) -> str:
    trimmed = value.strip()
    if not trimmed:
        raise KrewireError(ErrorCode.INVALID_ARGUMENT, f"{field} is required")
    return trimmed


def min_length(field: str, value: str, minimum: int) -> None:
    if len(value) < minimum:
        raise KrewireError(ErrorCode.INVALID_ARGUMENT, f"{field} must be at least {minimum} characters")


def max_length(field: str, value: str, maximum: int) -> None:
    if len(value) > maximum:
        raise KrewireError(ErrorCode.INVALID_ARGUMENT, f"{field} must be at most {maximum} characters")


def email(field: str, value: str) -> None:
    trimmed = value.strip()
    if "@" not in trimmed or " " in trimmed:
        raise KrewireError(ErrorCode.INVALID_ARGUMENT, f"{field} must be a valid email address")
    local, sep, domain = trimmed.partition("@")
    if not sep or not local or not domain or "." not in domain:
        raise KrewireError(ErrorCode.INVALID_ARGUMENT, f"{field} must be a valid email address")


def in_range(field: str, value: int | float, minimum: int | float, maximum: int | float) -> None:
    if value < minimum or value > maximum:
        raise KrewireError(ErrorCode.INVALID_ARGUMENT, f"{field} must be between {minimum} and {maximum}")
