"""
Bölüm 2: İlk FastAPI sunucusu (≈30 dk)
Çalıştır: python -m uvicorn bolum2_ilk_server:app --reload
Docs: http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI, Body, Query

app = FastAPI()

@app.get("/")
def merhaba():
   return {"mesaj": "Merhaba dünya!"}

@app.get("/kullanici/{ad}")
def selamla(ad: str):
   return {"mesaj": f"Merhaba, {ad}!"}

@app.get("/health") #http://127.0.0.1:8000/health
def health():
   return {"status": "ok"}

@app.get("/topla") #http://127.0.0.1:8000/topla
def topla(a: int = Query(...), b: int = Query(...)):
   return {"a": a, "b": b, "toplam": a + b}

@app.post("/echo")
def echo(payload: dict = Body(...)):
   return {"alinan": payload}

