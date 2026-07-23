from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Dummy database
items = {
    1: {"name": "Laptop", "price": 1500},
    2: {"name": "Phone", "price": 800},
}

class Item(BaseModel):
    name: str
    price: float

# CREATE
@app.post("/items")
def create_item(item: Item):
    new_id = max(items.keys()) + 1 if items else 1
    items[new_id] = item.dict()
    return {"id": new_id, **item.dict()}

# READ ALL
@app.get("/items")
def get_items():
    return items

# READ ONE
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, **items[item_id]}

# UPDATE
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    items[item_id] = item.dict()
    return {"id": item_id, **item.dict()}

# DELETE
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    deleted = items.pop(item_id)
    return {"msg": "Item deleted", "deleted": deleted}
