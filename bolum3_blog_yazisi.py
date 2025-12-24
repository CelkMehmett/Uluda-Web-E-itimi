"""Blog post örneği (kısa, runnable)."""

# Açıklama:
# - `BlogYazisi` Pydantic modeli `baslik`, `icerik`, `yazar` alanlarını doğrular.
# - `add_blog` gelen veriyi alır ve örnek cevap döndürür (gerçek projede DB kaydı yapılır).

from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

class BlogYazisi(BaseModel):
    baslik: str
    icerik: str
    yazar: str
"""
{
    "baslik": "Merhaba Dünya", 
    "icerik": "Bu benim ilk blog yazım.",
    "yazar": "Ahmet"
    }

"""


@app.post("/blog") #http://127.0.0.1:8000/blog
def add_blog(yazisi: BlogYazisi):
    return {"id": 1, "baslik": yazisi.baslik, "icerik": yazisi.icerik, "yazar": yazisi.yazar, "tarih": datetime.now(), "mesaj": "Blog yazısı eklendi"}
