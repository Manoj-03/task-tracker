from typing import List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/tasks",tags=["tasks"])

class TaskCreate(BaseModel):
    title: str

class TaskResponse(BaseModel):
    id: int
    title: str
    status: str

tasks_db = []

@router.post("", response_model = TaskResponse, status_code = 201)
def create_task(task: TaskCreate):
    new_task = {
        "id": len(tasks_db)+1,
        "title": task.title,
        "status": "OPEN"
    }

    tasks_db.append(new_task)
    return new_task

@router.get("", response_model = List[TaskResponse])
def list_tasks():
    return tasks_db

@router.get("/{task_id}", response_model = TaskResponse)
def get_task(task_id: int):
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code = 404, detail = "Task Not Found")

@router.put("/{task_id}", response_model = TaskResponse)
def mark_task_done(task_id: int):
    for task in tasks_db:
        if task["id"] == task_id:
            task["status"] = "DONE"
            return task
    raise HTTPException(status_code = 404, detail = "Task Not Found")

@router.delete("/{task_id}",status_code = 204)
def delete_task(task_id: int):
    for i, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db.pop(i)
            return
    raise HTTPException(status_code = 404, detail = "Task Not Found")