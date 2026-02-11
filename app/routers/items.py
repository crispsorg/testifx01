"""Items router."""
from fastapi import APIRouter, HTTPException
from app.models.item import Item, ItemCreate

router = APIRouter()

# In-memory storage for demo
items_db: dict[int, Item] = {}
current_id = 0


@router.get("/")
async def list_items() -> list[Item]:
    """List all items."""
    return list(items_db.values())


@router.get("/{item_id}")
async def get_item(item_id: int) -> Item:
    """Get a specific item by ID."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]


@router.post("/", status_code=201)
async def create_item(item: ItemCreate) -> Item:
    """Create a new item."""
    global current_id
    current_id += 1
    new_item = Item(id=current_id, **item.model_dump())
    items_db[current_id] = new_item
    return new_item


@router.delete("/{item_id}", status_code=204)
async def delete_item(item_id: int) -> None:
    """Delete an item."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del items_db[item_id]
