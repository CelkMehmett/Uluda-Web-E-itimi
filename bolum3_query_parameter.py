"""Query parameter örneği (kısa)."""

# Açıklama:
# - Query parametreleri URL'de `?param=deger` şeklinde gelir.
# - Burada `yas` ve `sehir` opsiyonel olarak okunur ve filtre bilgisi döndürülür.

from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def list_users(yas: int = None, sehir: str = None):
    return {"filtre": {"yas": yas, "sehir": sehir}, "mesaj": "Filtrelendi"}

