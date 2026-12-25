from dataclasses import dataclass
import math
import re


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower().strip()).strip("-")


def paginate(items: list, page: int = 1, page_size: int = 20) -> dict:
    size = max(1, page_size)
    pg = max(1, page)
    total = len(items)
    start = (pg - 1) * size
    return {
        "items": items[start : start + size],
        "page": pg,
        "page_size": size,
        "total": total,
        "total_pages": max(1, math.ceil(total / size)),
    }


@dataclass(frozen=True)
class Money:
    amount_minor: int
    currency: str

    def add(self, other: "Money") -> "Money":
        if self.currency != other.currency:
            raise ValueError(f"currency mismatch: {self.currency} vs {other.currency}")
        return Money(self.amount_minor + other.amount_minor, self.currency)
