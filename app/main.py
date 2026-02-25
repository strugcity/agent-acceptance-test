import uuid

from fastapi import FastAPI

from app.models import ItemCreate, ItemResponse

app = FastAPI()

# In-memory store
items_db: dict[str, dict] = {}


@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(item: ItemCreate) -> ItemResponse:
    item_id = str(uuid.uuid4())
    record = {"id": item_id, "name": item.name, "quantity": item.quantity}
    items_db[item_id] = record
    return ItemResponse(**record)
