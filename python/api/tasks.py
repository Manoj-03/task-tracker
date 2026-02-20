from typing import List
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from python.database.session import SessionLocal
from python.repository.task_repository import TaskRepository
from python.service.task_service import TaskService
from python.database.session import get_db

router = APIRouter(prefix="/tasks",tags=["tasks"])

class TaskCreate(BaseModel):
    title: str

class TaskResponse(BaseModel):
    id: int
    title: str
    status: str

    class Config:
        orm_mode = True

repository = TaskRepository()
service = TaskService(repository)

# CREATE
@router.post("", response_model = TaskResponse, status_code = 201)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return service.add_task(db,task.title)

# READ ALL
@router.get("", response_model = List[TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    return service.get_all_tasks(db)

# READ BY ID
@router.get("/{task_id}", response_model = TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    try:
        return service.list_task_by_id(db,task_id)
    except ValueError as e:
        raise HTTPException(status_code = 404, detail = str(e))

# UPDATE (mark as DONE)
@router.put("/{task_id}", response_model = TaskResponse)
def mark_task_done(task_id: int, db: Session = Depends(get_db)):
    try:
        return service.mark_task_done(db,task_id)
    except ValueError as e:
        raise HTTPException(status_code = 404, detail = str(e))

# DELETE
@router.delete("/{task_id}",status_code = 204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    try:
        service.delete_task(db,task_id)
        return
    except ValueError as e:
        raise HTTPException(status_code = 404, detail = str(e))