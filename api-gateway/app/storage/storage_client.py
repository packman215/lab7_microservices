import httpx
from app.domain.errors import ItemNotFoundError, StorageUnavailableError
from app.domain.models import Item


class HttpStorageClient:
    def __init__(self, base_url: str, timeout_s: float) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout_s = timeout_s

    def create(self, item: Item) -> Item:
        try:
            response = httpx.post(
                f"{self._base_url}/internal/items",
                json={"id": item.id, "title": item.title, "description": item.description},
                timeout=self._timeout_s,
            )
            response.raise_for_status()
            return self._to_item(response.json())
        except httpx.HTTPStatusError as exc:
            raise StorageUnavailableError("storage returned an error") from exc
        except httpx.RequestError as exc:
            raise StorageUnavailableError("storage service is unavailable") from exc

    def get(self, item_id: str) -> Item:
        try:
            response = httpx.get(
                f"{self._base_url}/internal/items/{item_id}", timeout=self._timeout_s
            )
            if response.status_code == 404:
                raise ItemNotFoundError(item_id)
            response.raise_for_status()
            return self._to_item(response.json())
        except ItemNotFoundError:
            raise
        except (httpx.HTTPStatusError, httpx.RequestError) as exc:
            raise StorageUnavailableError("storage service is unavailable") from exc

    def list_all(self) -> list[Item]:
        try:
            response = httpx.get(f"{self._base_url}/internal/items", timeout=self._timeout_s)
            response.raise_for_status()
            return [self._to_item(row) for row in response.json()]
        except (httpx.HTTPStatusError, httpx.RequestError) as exc:
            raise StorageUnavailableError("storage service is unavailable") from exc

    @staticmethod
    def _to_item(data: dict) -> Item:
        return Item(id=data["id"], title=data["title"], description=data.get("description", ""))
