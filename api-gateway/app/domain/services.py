from uuid import uuid4
from app.domain.models import Item
from app.domain.ports import ItemStorage


class GatewayItemService:
    def __init__(self, storage: ItemStorage) -> None:
        self._storage = storage

    def create(self, title: str, description: str = "") -> Item:
        if not title.strip():
            raise ValueError("title must not be empty")
        item = Item(id=str(uuid4()), title=title.strip(), description=description)
        return self._storage.create(item)

    def get(self, item_id: str) -> Item:
        return self._storage.get(item_id)

    def list_all(self) -> list[Item]:
        return self._storage.list_all()
