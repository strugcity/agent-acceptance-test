import uuid

from pydantic import BaseModel, field_validator


class ItemCreate(BaseModel):
    name: str
    quantity: int

    @field_validator("quantity")
    @classmethod
    def quantity_must_be_positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("quantity must be a positive integer")
        return v


class ItemResponse(BaseModel):
    id: str
    name: str
    quantity: int
