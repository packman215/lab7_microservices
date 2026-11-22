from fastapi import APIRouter, HTTPException, Request, status
from app.api.schemas import ItemResponse
from app.domain.errors import ItemNotFoundError
from app.domain.models import Item

router = APIRouter()


@router.post("/internal/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemResponse, request: Request) -> ItemResponse:
    service = request.app.state.item_service
    try:
        item = service.create(
            Item(
                id=payload.id,
                title=payload.title,
                description=payload.description,
            )
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return ItemResponse(id=item.id, title=item.title, description=item.description)


@router.get("/internal/items", response_model=list[ItemResponse])
def list_items(request: Request) -> list[ItemResponse]:
    return [ItemResponse(id=i.id, title=i.title, description=i.description)
            for i in request.app.state.item_service.list_all()]


@router.get("/internal/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: str, request: Request) -> ItemResponse:
    try:
        item = request.app.state.item_service.get(item_id)
    except ItemNotFoundError as exc:
        raise HTTPException(status_code=404, detail="item not found") from exc
    return ItemResponse(id=item.id, title=item.title, description=item.description)
