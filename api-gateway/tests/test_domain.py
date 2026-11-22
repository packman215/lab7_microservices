import pytest
from app.domain.models import Item
from app.domain.services import GatewayItemService


class FakeStorage:
    def __init__(self) -> None:
        self.items: dict[str, Item] = {}

    def create(self, item: Item) -> Item:
        self.items[item.id] = item
        return item

    def get(self, item_id: str) -> Item:
        return self.items[item_id]

    def list_all(self) -> list[Item]:
        return list(self.items.values())


def test_create_generates_id_and_trims_title() -> None:
    service = GatewayItemService(FakeStorage())
    item = service.create("  Hello  ", "Body")
    assert item.title == "Hello"
    assert item.id


def test_create_rejects_blank_title() -> None:
    with pytest.raises(ValueError, match="title"):
        GatewayItemService(FakeStorage()).create("   ")


def test_get_and_list_use_storage_port() -> None:
    service = GatewayItemService(FakeStorage())
    created = service.create("One")
    assert service.get(created.id) == created
    assert service.list_all() == [created]
