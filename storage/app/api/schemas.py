from pydantic import BaseModel


class ItemResponse(BaseModel):
    id: str
    title: str
    description: str
