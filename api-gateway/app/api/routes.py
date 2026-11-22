import logging
from fastapi import APIRouter, HTTPException, Request, status
from app.api.schemas import ItemCreate, ItemResponse
from app.domain.errors import ItemNotFoundError, StorageUnavailableError

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate, request: Request) -> ItemResponse:
    try:
        item = request.app.state.item_service.create(payload.title, payload.description)
    except StorageUnavailableError as exc:
        logger.error("Downstream storage failure during create: %s", exc)
        raise HTTPException(status_code=503, detail="Storage service is unavailable") from exc
    return ItemResponse(id=item.id, title=item.title, description=item.description)


@router.get("/items", response_model=list[ItemResponse])
def list_items(request: Request) -> list[ItemResponse]:
    try:
        items = request.app.state.item_service.list_all()
    except StorageUnavailableError as exc:
        logger.error("Downstream storage failure during list: %s", exc)
        raise HTTPException(status_code=503, detail="Storage service is unavailable") from exc
    return [ItemResponse(id=i.id, title=i.title, description=i.description) for i in items]


@router.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: str, request: Request) -> ItemResponse:
    try:
        item = request.app.state.item_service.get(item_id)
    except ItemNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Item not found") from exc
    except StorageUnavailableError as exc:
        logger.error("Downstream storage failure during get: %s", exc)
        raise HTTPException(status_code=503, detail="Storage service is unavailable") from exc
    return ItemResponse(id=item.id, title=item.title, description=item.description)
