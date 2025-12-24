"""BÖLÜM 1 — Web'in Temel Mantığı (dolduruldu)

Amaç:
- Client (istemci) ve Server (sunucu) arasındaki temel istek/cevap döngüsünü anlamak.
- HTTP metodlarını ve status kodlarını örneklerle görmek.

1) Client - Server modeli
- Client: Tarayıcı, mobil uygulama veya başka bir program. İstek (request) gönderir.
- Server: İsteği alır, işler ve cevap (response) döner.

Örnek akış (basit):
1. Client -> GET /users/5
2. Server -> 200 OK + JSON body

2) HTTP metodları (kısa)
- GET: Veri almak
- POST: Yeni veri oluşturmak
- PUT/PATCH: Var olan veriyi güncellemek
- DELETE: Veri silmek

3) JSON örneği
Örnek JSON body (POST/PUT ile gönderilir):
{
	"id": 5,
	"name": "Ahmet",
	"age": 28
}

4) Örnek curl komutları
- GET:
	curl -sS http://127.0.0.1:8000/users/5
- POST:
	curl -sS -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d '{"name":"Ahmet","age":28}'

5) Yaygın status kodları
- 200 OK — Başarılı istek
- 201 Created — Kaynak oluşturuldu
- 204 No Content — Başarılı, içerik yok (ör. başarılı silme)
- 400 Bad Request — Geçersiz istek/veri
- 401 Unauthorized — Yetkisiz
- 404 Not Found — Kaynak bulunamadı
- 500 Internal Server Error — Sunucu hatası

Kısa alıştırma (terminalde):
1) Sanal ortam kurun, `pip install fastapi uvicorn`
2) Küçük bir uygulama dosyası oluşturun ve aşağıdaki örneği çalıştırın:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def root():
		return {'mesaj': 'Merhaba Dünya'}

# Çalıştır: uvicorn dosya_adi:app --reload
```

Bu dosya ders sunumu amaçlıdır — daha fazla uygulama `bolum2_ilk_server.py` ve sonraki örneklerde bulunur.
"""

print(__doc__)
