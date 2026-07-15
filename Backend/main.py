"""
TASK MANAGER — BACKEND
-----------------------
This one file does three jobs:
1. Defines what a "Task" looks like (the Model)
2. Talks to the database (create/read/update/delete rows)
3. Exposes that as a web API the React frontend can call

Run it with:  uvicorn main:app --reload
"""

from datetime import datetime
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, Field, create_engine, Session, select

# ---------------------------------------------------------------------------
# 1. THE MODEL — this is the "shape" of a task.
# ---------------------------------------------------------------------------

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    priority: str = "medium"
    due_date: Optional[datetime] = Field(default=None)
    done: bool = False


# Validation schema for CREATING a task
class TaskCreate(SQLModel):
    title: str
    description: Optional[str] = None
    priority: str = "medium"
    due_date: Optional[datetime] = None  # Correctly typed as datetime


# Validation schema for UPDATING a task
class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    done: Optional[bool] = None
    due_date: Optional[datetime] = None  # Correctly typed as datetime


# ---------------------------------------------------------------------------
# 2. THE DATABASE
# ---------------------------------------------------------------------------

engine = create_engine("sqlite:///tasks.db")


def init_db():
    SQLModel.metadata.create_all(engine)


# ---------------------------------------------------------------------------
# 3. THE API
# ---------------------------------------------------------------------------

app = FastAPI(title="Task Manager API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.on_event("startup")(init_db)


@app.get("/tasks", response_model=list[Task])
def list_tasks():
    with Session(engine) as session:
        return session.exec(select(Task).order_by(Task.id)).all()


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskCreate):
    with Session(engine) as session:
        task = Task.model_validate(payload)
        session.add(task)
        session.commit()
        session.refresh(task)
        return task


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskUpdate):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        updates = payload.model_dump(exclude_unset=True)
        for field, value in updates.items():
            setattr(task, field, value)

        session.add(task)
        session.commit()
        session.refresh(task)
        return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        session.delete(task)
        session.commit()