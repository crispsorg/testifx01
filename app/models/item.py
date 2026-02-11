"""Item models."""
from pydantic import BaseModel


class ItemBase(BaseModel):
    """Base item model."""

    name: str
    description: str | None = None
    price: float


class ItemCreate(ItemBase):
    """Model for creating items."""

    pass


class Item(ItemBase):
    """Item model with ID."""

    id: int

    model_config = {"from_attributes": True}
