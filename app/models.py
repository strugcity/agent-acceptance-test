from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    name: str
    quantity: int = Field(
        ..., gt=0, description="Quantity must be a positive integer"
    )


class ItemResponse(BaseModel):
    id: int
    name: str
    quantity: int
