"""Bonus: kitap kütüphanesi — kısa, runnable CRUD + stats."""

# Açıklama:
# - `Kitap` modeli: `id`, `baslik`, `yazar`, `sayfa`, `okundu`, `sahip`.
# - Bellekte `kitap_listesi` ve `next_id` ile basit CRUD sağlanır.
# - Endpoints: GET /kitaplar, GET /kitaplar/{id}, GET /kitaplar/sahip/{sahip}, POST /kitaplar, PUT /kitaplar/{id}, DELETE /kitaplar/{id}, GET /istatistikler

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Kitap(BaseModel):
    id: int = None
    baslik: str
    yazar: str
    sayfa: int
    okundu: bool = False
    sahip: str = "Sistem"

kitap_listesi: List[Kitap] = []
next_id = 1

@app.get("/kitaplar", response_model=List[Kitap])
def get_kitaplar():
    return kitap_listesi

@app.get("/kitaplar/{kitap_id}", response_model=Kitap)
def get_kitap(kitap_id: int):
    for kitap in kitap_listesi:
        if kitap.id == kitap_id:
            return kitap
    raise HTTPException(status_code=404, detail="Kitap bulunamadı")

@app.get("/kitaplar/sahip/{sahip}", response_model=List[Kitap])
def get_kitaplar_by_owner(sahip: str):
    return [k for k in kitap_listesi if k.sahip == sahip]

@app.post("/kitaplar", response_model=Kitap, status_code=201)
def add_kitap(kitap: Kitap):
    global next_id
    kitap.id = next_id
    next_id += 1
    kitap_listesi.append(kitap)
    return kitap

@app.put("/kitaplar/{kitap_id}", response_model=Kitap)
def update_kitap(kitap_id: int, updated_kitap: Kitap):
    for i, kitap in enumerate(kitap_listesi):
        if kitap.id == kitap_id:
            updated_kitap.id = kitap_id
            kitap_listesi[i] = updated_kitap
            return updated_kitap
    raise HTTPException(status_code=404, detail="Kitap bulunamadı")

@app.delete("/kitaplar/{kitap_id}", status_code=204)
def delete_kitap(kitap_id: int):
    global kitap_listesi
    for i, kitap in enumerate(kitap_listesi):
        if kitap.id == kitap_id:
            kitap_listesi.pop(i)
            return
    raise HTTPException(status_code=404, detail="Kitap bulunamadı")

@app.get("/istatistikler")
def get_stats():
    okunmus = sum(1 for k in kitap_listesi if k.okundu)
    return {"toplam_kitap": len(kitap_listesi), "okunmus_kitap": okunmus, "okunmamis_kitap": len(kitap_listesi) - okunmus}

