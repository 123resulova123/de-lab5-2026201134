# api.py - Oz API-m (FastAPI)
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Mənim API-m", version="1.0")

# yaddasda sade "baza"
items = {
    1: {"id": 1, "name": "Noutbuk", "price": 1500.0},
    2: {"id": 2, "name": "Mouse", "price": 25.5},
}
next_id = 3


class ItemIn(BaseModel):
    name: str
    price: float


@app.get("/")
def home():
    return {"message": "API isleyir", "docs": "/docs"}


@app.get("/items")
def list_items():
    return list(items.values())


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Tapilmadi")
    return items[item_id]


@app.post("/items", status_code=201)
def create_item(item: ItemIn):
    global next_id
    items[next_id] = {"id": next_id, **item.model_dump()}
    next_id += 1
    return items[next_id - 1]


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Tapilmadi")
    return {"deleted": items.pop(item_id)}


@app.get("/stats")
def stats():
    prices = [i["price"] for i in items.values()]
    return {"count": len(prices), "total": round(sum(prices), 2),
            "average": round(sum(prices) / len(prices), 2) if prices else 0}
