"""Minimal test examples using TestClient (runnable)."""

# Açıklama:
# - `TestClient` ile FastAPI uygulaması çalıştırmadan endpointleri test ediyoruz.
# - Testler sırayla: boş liste kontrolü, öğe oluşturma, oluşturulan öğenin listede görünmesi.

from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    id: int = None
    name: str
    price: float

items = []
next_id = 1

@app.get("/items")
def get_items():
    return items

@app.post("/items", status_code=201)
def create_item(item: Item):
    global next_id
    item.id = next_id
    next_id += 1
    items.append(item)
    return item

client = TestClient(app)

def test_get_items_empty():
    response = client.get("/items")
    assert response.status_code == 200
    assert response.json() == []

def test_create_item():
    response = client.post("/items", json={"name": "Laptop", "price": 1000})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Laptop"
    assert data["price"] == 1000
    assert data["id"] is not None

def test_get_items_after_create():
    response = client.get("/items")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert data[0]["name"] == "Laptop"

if __name__ == "__main__":
    test_get_items_empty()
    test_create_item()
    test_get_items_after_create()
    print("Tüm kısa testler çalıştı.")

