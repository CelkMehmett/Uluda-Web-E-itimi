"""Todo API (CRUD) - minimal, runnable örnek."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()
"""Todo API (CRUD) - minimal, runnable örnek."""

# Açıklama:
# - `Todo` modeli: `id`, `baslik`, `aciklama`, `tamamlandi`.
# - Bellekte tutulan `todo_listesi` ve `next_id` ile basit CRUD yapılır.
# - Endpoints:
#    GET  /todos           -> Tüm todolar
#    GET  /todos/{id}      -> Tek todo (404 yoksa)
#    POST /todos           -> Yeni todo (201)
#    PUT  /todos/{id}      -> Güncelleme
#    DELETE /todos/{id}    -> Silme (204)
# - CORS eklendi, frontend fetch isteklerine izin verir.

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Todo(BaseModel):
    id: int = None
    baslik: str
    aciklama: str = ""
    tamamlandi: bool = False

todo_listesi: List[Todo] = []
next_id = 1

@app.get("/todos", response_model=List[Todo])
def get_todos():
    return todo_listesi

@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    for todo in todo_listesi:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo bulunamadı")

@app.post("/todos", response_model=Todo, status_code=201)
def create_todo(todo: Todo):
    global next_id
    todo.id = next_id
    next_id += 1
    todo_listesi.append(todo)
    return todo

@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, updated_todo: Todo):
    for i, todo in enumerate(todo_listesi):
        if todo.id == todo_id:
            updated_todo.id = todo_id
            todo_listesi[i] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404, detail="Todo bulunamadı")

@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    global todo_listesi
    for i, todo in enumerate(todo_listesi):
        if todo.id == todo_id:
            todo_listesi.pop(i)
            return
    raise HTTPException(status_code=404, detail="Todo bulunamadı")


from fastapi.responses import FileResponse
from pathlib import Path


@app.get("/", include_in_schema=False)
def serve_frontend():
    """Serve the single-file frontend at root using an absolute path.

    This ensures the file is found regardless of the current working directory
    when uvicorn is started.
    """
    p = Path(__file__).resolve().parent / 'frontend' / 'index.html'
    if not p.exists():
        raise HTTPException(status_code=404, detail=f'Frontend not found: {p}')
    return FileResponse(str(p))
# next_id - Sonraki todoyu hangi ID'ye atayacağız?

# İlki 1 olacak, sonra 2, 3, 4...

