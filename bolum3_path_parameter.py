"""Path parameter örneği (kısa)."""

# Açıklama:
# - `user_id` path parametresi URL içinden alınır ve FastAPI tarafından tipe çevrilir.
# - Fonksiyon basit JSON cevabı döndürür.

from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id, "name": f"Kullanıcı {user_id}"}

