import logging
import uvicorn
from fastapi import FastAPI
from app.api.routes import router
from app.config import get_settings
from app.domain.services import GatewayItemService
from app.storage.storage_client import HttpStorageClient

settings = get_settings()
logging.basicConfig(level=settings.log_level.upper(), format="%(levelname)s %(name)s %(message)s")
app = FastAPI(title="API Gateway", version="1.0.0")
storage_client = HttpStorageClient(settings.storage_base_url, settings.request_timeout_s)
app.state.item_service = GatewayItemService(storage_client)
app.include_router(router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run(
        app,
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level.lower(),
    )
