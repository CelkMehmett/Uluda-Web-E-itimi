"""Gelişmiş örnek: Todo API using SQLite (sqlite3) - basit, bağımsız dosya.

- Calistirma: python -m uvicorn bolum4_todo_api_sqlite:app --reload
- DB dosyasi: `todos.db` (aynı dizinde) — otomatik oluşturulur.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import sqlite3
from sqlite3 import Connection
from pathlib import Path

DB_PATH = Path(__file__).with_name('todos.db')

def get_conn() -> Connection:
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            baslik TEXT NOT NULL,
            aciklama TEXT,
            tamamlandi INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()
    conn.close()

init_db()

app = FastAPI()

class TodoIn(BaseModel):
    baslik: str
    aciklama: str = ""
    tamamlandi: bool = False

class TodoOut(TodoIn):
    id: int

@app.get('/todos', response_model=List[TodoOut])
def list_todos():
    conn = get_conn()
    rows = conn.execute('SELECT id, baslik, aciklama, tamamlandi FROM todos').fetchall()
    conn.close()
    return [{**dict(r), 'tamamlandi': bool(r['tamamlandi'])} for r in rows]

@app.get('/todos/{todo_id}', response_model=TodoOut)
def get_todo(todo_id: int):
    conn = get_conn()
    row = conn.execute('SELECT id, baslik, aciklama, tamamlandi FROM todos WHERE id = ?', (todo_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail='Todo bulunamadı')
    return {**dict(row), 'tamamlandi': bool(row['tamamlandi'])}

@app.post('/todos', response_model=TodoOut, status_code=201)
def create_todo(todo: TodoIn):
    conn = get_conn()
    cur = conn.execute('INSERT INTO todos (baslik, aciklama, tamamlandi) VALUES (?, ?, ?)', (todo.baslik, todo.aciklama, int(todo.tamamlandi)))
    conn.commit()
    todo_id = cur.lastrowid
    conn.close()
    return {**todo.dict(), 'id': todo_id}

@app.put('/todos/{todo_id}', response_model=TodoOut)
def update_todo(todo_id: int, todo: TodoIn):
    conn = get_conn()
    cur = conn.execute('UPDATE todos SET baslik = ?, aciklama = ?, tamamlandi = ? WHERE id = ?', (todo.baslik, todo.aciklama, int(todo.tamamlandi), todo_id))
    conn.commit()
    if cur.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail='Todo bulunamadı')
    row = conn.execute('SELECT id, baslik, aciklama, tamamlandi FROM todos WHERE id = ?', (todo_id,)).fetchone()
    conn.close()
    return {**dict(row), 'tamamlandi': bool(row['tamamlandi'])}

@app.delete('/todos/{todo_id}', status_code=204)
def delete_todo(todo_id: int):
    conn = get_conn()
    cur = conn.execute('DELETE FROM todos WHERE id = ?', (todo_id,))
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail='Todo bulunamadı')
    return
