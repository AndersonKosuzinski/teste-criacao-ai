from uuid import uuid4

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/items", tags=["items"])

items_db: dict[str, dict] = {}


class ItemCreate(BaseModel):
    name: str
    description: str


class ItemResponse(BaseModel):
    id: str
    name: str
    description: str


@router.get("/", response_model=list[ItemResponse])
def list_items():
    return [{"id": k, **v} for k, v in items_db.items()]


@router.post("/", response_model=ItemResponse, status_code=201)
def create_item(item: ItemCreate):
    item_id = uuid4().hex[:8]
    items_db[item_id] = {"name": item.name, "description": item.description}
    return {"id": item_id, **items_db[item_id]}


@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: str):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return {"id": item_id, **items_db[item_id]}


@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: str):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    del items_db[item_id]
