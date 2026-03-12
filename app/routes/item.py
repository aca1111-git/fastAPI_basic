from fastapi import APIRouter
from app.models.item import Item

router = APIRouter()

# 임시 DB
fake_items_db = []


# -----------------------
# CREATE
# -----------------------
@router.post("/items/")
async def create_item(item: Item):
    fake_items_db.append(item)
    return item


# -----------------------
# LIST
# -----------------------
@router.get("/items/")
async def read_item_list(skip: int = 0, limit: int = 10):
    return fake_items_db[skip: skip + limit]


# -----------------------
# DETAIL
# -----------------------
@router.get("/items/{item_id}")
async def read_item(item_id: int):
    return fake_items_db[item_id - 1]


# -----------------------
# UPDATE
# -----------------------
@router.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    fake_items_db[item_id - 1] = item
    return fake_items_db[item_id - 1]


# -----------------------
# DELETE
# -----------------------
@router.delete("/items/{item_id}")
async def delete_item(item_id: int):
    fake_items_db.remove(fake_items_db[item_id - 1])
    return {"deleted_id": item_id}