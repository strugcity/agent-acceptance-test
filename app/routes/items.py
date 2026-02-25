from fastapi import APIRouter, status

from app.models import ItemCreate, ItemResponse

router = APIRouter()

# In-memory storage
_items: list[dict] = []
_next_id: int = 1


@router.post("/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate) -> ItemResponse:
    """Create a new item and return it with an auto-generated ID."""
    global _next_id

    new_item = ItemResponse(
        id=_next_id,
        name=item.name,
        quantity=item.quantity,
    )
    _items.append(new_item.model_dump())
    _next_id += 1

    return new_item
