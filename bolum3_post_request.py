"""Bölüm 3: POST örneği — Pydantic ile body alımı (kısa, runnable)."""

# Açıklama:
# - `Kullanici` modeli gelen JSON body'sini doğrular.
# - `create_user` endpoint'i `Kullanici` alır ve onay JSON'u döner.

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Kullanici(BaseModel):
    isim: str
    email: str
    yas: int

@app.post("/users")
def create_user(kullanici: Kullanici):
    return {"mesaj": "Kullanıcı oluşturuldu", "veri": kullanici}
