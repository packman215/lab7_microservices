import logging

import uvicorn
from typing import Union
from fastapi import FastAPI

from app.api.routes import router
from app.config import get_settings
from app.domain.services import ItemService
from app.storage.repository import InMemoryItemRepository, PostgresItemRepository

settings = get_settings()
logging.basicConfig(level=settings.log_level.upper(), format="%(levelname)s %(name)s %(message)s")
app = FastAPI(title="Storage Service", version="1.0.0")

repository: Union[PostgresItemRepository, InMemoryItemRepository]

if settings.database_url:
    repository = PostgresItemRepository(settings.database_url)
    repository.initialize()
else:
    repository = InMemoryItemRepository()

app.state.item_service = ItemService(repository)
app.include_router(router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run(app, host=settings.host, port=settings.port, log_level=settings.log_level.lower())
