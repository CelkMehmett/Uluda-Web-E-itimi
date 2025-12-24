"""Kısa örnek: path, query ve POST parametreleri bir arada (runnable)."""

# Açıklama:
# - Path param: `/users/{user_id}` ile URL içinden değer alır.
# - Query param: `/users?yas=...&sehir=...` ile filtreleme yapılır.
# - POST örneği: `Kullanici` Pydantic modeli kullanılarak body alınır.

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id, "name": f"Kullanıcı {user_id}"}

@app.get("/users")
def list_users(yas: int  = None, sehir: Optional[str] = None):
    return {"filtre": {"yas": yas, "sehir": sehir}}

class Kullanici(BaseModel):
    isim: str
    email: str
    yas: int

@app.post("/users")
def create_user(kullanici: Kullanici):
    return {"mesaj": "Kullanıcı oluşturuldu", "veri": kullanici}
