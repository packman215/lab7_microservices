from app.domain.errors import ItemNotFoundError
from app.domain.models import Item
from app.domain.ports import ItemRepository


class ItemService:
    def __init__(self, repository: ItemRepository) -> None:
        self._repository = repository

    def create(self, item: Item) -> Item:
        if not item.title.strip():
            raise ValueError("title must not be empty")
        self._repository.save(item)
        return item

    def get(self, item_id: str) -> Item:
        item = self._repository.get(item_id)
        if item is None:
            raise ItemNotFoundError(item_id)
        return item

    def list_all(self) -> list[Item]:
        return self._repository.list_all()
