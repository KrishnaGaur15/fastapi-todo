from fastapi import FastAPI, Request, HTTPException, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from datetime import datetime
from typing import Optional
import sqlite3
import os

DB_PATH = os.getenv("DB_PATH", "tasks.db")

app = FastAPI()

templates = Jinja2Templates(directory="templates")


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT,
            status TEXT NOT NULL DEFAULT 'pending',
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


init_db()


def row_to_dict(row: sqlite3.Row) -> dict:
    return {k: row[k] for k in row.keys()}


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks ORDER BY due_date IS NULL, due_date, created_at DESC")
    tasks = [row_to_dict(r) for r in cur.fetchall()]
    conn.close()

    for task in tasks:
        if task["due_date"]:
            dt = datetime.strptime(task["due_date"], "%Y-%m-%d")
            task["due_date"] = dt.strftime("%d-%m-%Y")

    return templates.TemplateResponse(request, "list.html", {"tasks": tasks})


@app.get("/tasks/new", response_class=HTMLResponse)
def new_task_form(request: Request):
    return templates.TemplateResponse(request, "add.html", {})


@app.post("/tasks/new")
def handle_new_task(
    title: str = Form(...),
    description: str = Form(""),
    due_date: Optional[str] = Form(None),
    status: str = Form("pending"),
):
    conn = get_conn()
    cur = conn.cursor()
    created_at = datetime.utcnow().isoformat()
    cur.execute(
        "INSERT INTO tasks (title, description, due_date, status, created_at) VALUES (?, ?, ?, ?, ?)",
        (title, description, due_date or None, status, created_at),
    )
    conn.commit()
    conn.close()
    return RedirectResponse(url="/", status_code=303)


@app.get("/tasks/{task_id}/edit", response_class=HTMLResponse)
def edit_task_form(request: Request, task_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = cur.fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Task not found")


    task = row_to_dict(row)
    if task["due_date"]:
        dt = datetime.strptime(task["due_date"], "%Y-%m-%d")
        task["due_date"] = dt.strftime("%Y-%m-%d")

    return templates.TemplateResponse(request, "edit.html", {"task": task})


@app.post("/tasks/{task_id}/edit")
def handle_edit_task(
    task_id: int,
    title: str = Form(...),
    description: str = Form(""),
    due_date: Optional[str] = Form(None),
    status: str = Form("pending"),
):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "UPDATE tasks SET title=?, description=?, due_date=?, status=? WHERE id=?",
        (title, description, due_date, status, task_id),
    )
    conn.commit()
    conn.close()
    return RedirectResponse(url="/", status_code=303)


@app.post("/tasks/{task_id}/delete")
def delete_task(task_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return RedirectResponse(url="/", status_code=303)
