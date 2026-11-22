import pytest
from app.domain.errors import ItemNotFoundError
from app.domain.models import Item
from app.domain.services import ItemService
from app.storage.repository import InMemoryItemRepository


def make_service() -> ItemService:
    return ItemService(InMemoryItemRepository())


def test_create_and_get_item() -> None:
    service = make_service()
    item = Item("1", "Title", "Description")
    service.create(item)
    assert service.get("1") == item


def test_create_rejects_blank_title() -> None:
    with pytest.raises(ValueError, match="title"):
        make_service().create(Item("1", "  "))


def test_missing_item_raises_domain_error() -> None:
    with pytest.raises(ItemNotFoundError):
        make_service().get("missing")
