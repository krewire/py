class MemoryRepository:
    def __init__(self) -> None:
        self._items: dict[str, object] = {}

    def put(self, item_id: str, item: object) -> None:
        self._items[item_id] = item

    def get(self, item_id: str) -> object | None:
        return self._items.get(item_id)

    def delete(self, item_id: str) -> bool:
        return self._items.pop(item_id, None) is not None

    def count(self) -> int:
        return len(self._items)
