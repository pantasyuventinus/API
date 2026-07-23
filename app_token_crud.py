from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

app = FastAPI()

# Security
security = HTTPBearer()
API_TOKEN = "mysecrettoken123"

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    if credentials.credentials != API_TOKEN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid or missing token"
        )
    return credentials.credentials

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
def create_item(item: Item, token: str = Depends(verify_token)):
    new_id = max(items.keys()) + 1 if items else 1
    items[new_id] = item.dict()
    return {"id": new_id, **item.dict()}

# READ ALL
@app.get("/items")
def get_items(token: str = Depends(verify_token)):
    return items

# READ ONE
@app.get("/items/{item_id}")
def get_item(item_id: int, token: str = Depends(verify_token)):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, **items[item_id]}

# UPDATE
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item, token: str = Depends(verify_token)):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    items[item_id] = item.dict()
    return {"id": item_id, **item.dict()}

# DELETE
@app.delete("/items/{item_id}")
def delete_item(item_id: int, token: str = Depends(verify_token)):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    deleted = items.pop(item_id)
    return {"msg": "Item deleted", "deleted": deleted}
