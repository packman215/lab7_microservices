
import psycopg
from psycopg.rows import dict_row

from app.domain.models import Item


class InMemoryItemRepository:
    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    def save(self, item: Item) -> None:
        self._items[item.id] = item

    def get(self, item_id: str) -> Item | None:
        return self._items.get(item_id)

    def list_all(self) -> list[Item]:
        return list(self._items.values())


class PostgresItemRepository:
    def __init__(self, database_url: str) -> None:
        self._database_url = database_url

    def initialize(self) -> None:
        with psycopg.connect(self._database_url) as connection:
            connection.execute(
                """CREATE TABLE IF NOT EXISTS items (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT ''
                )"""
            )

    def save(self, item: Item) -> None:
        with psycopg.connect(self._database_url) as connection:
            connection.execute(
                """INSERT INTO items (id, title, description) VALUES (%s, %s, %s)
                   ON CONFLICT (id) DO UPDATE SET title = EXCLUDED.title,
                   description = EXCLUDED.description""",
                (item.id, item.title, item.description),
            )

    def get(self, item_id: str) -> Item | None:
        with psycopg.connect(self._database_url, row_factory=dict_row) as connection:
            row = connection.execute(
                "SELECT id, title, description FROM items WHERE id = %s", (item_id,)
            ).fetchone()
        return Item(**row) if row else None

    def list_all(self) -> list[Item]:
        with psycopg.connect(self._database_url, row_factory=dict_row) as connection:
            rows = connection.execute(
                "SELECT id, title, description FROM items ORDER BY id"
            ).fetchall()
        return [Item(**row) for row in rows]
