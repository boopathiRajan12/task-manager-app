from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# Connect to DB
def get_db():
    conn = sqlite3.connect("tasks.db")
    conn.row_factory = sqlite3.Row
    return conn

# Model for tasks
class Task(BaseModel):
    title: str
    description: str
    status: str = "pending"

# Create table when API starts
@app.on_event("startup")
def startup():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            description TEXT,
            status TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

# Create a task
@app.post("/tasks")
def create_task(task: Task):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, description, status) VALUES (?, ?, ?)",
        (task.title, task.description, task.status)
    )
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return {"task_id": task_id}

# Get all tasks
@app.get("/tasks")
def get_tasks():
    conn = get_db()
    rows = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return [dict(row) for row in rows]

# Update a task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    conn = get_db()
    conn.execute(
        "UPDATE tasks SET title=?, description=?, status=? WHERE id=?",
        (task.title, task.description, task.status, task_id)
    )
    conn.commit()
    conn.close()
    return {"message": "Task updated"}

# Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return {"message": "Task deleted"}
