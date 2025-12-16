from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from sqlalchemy.orm import Session

from app.schemas import TaskRead, TaskCreate, TaskUpdate
from app.services import TaskService
from app.database import get_db

router = APIRouter(prefix="/tasks", tags=["tasks"])


def get_service(db: Session = Depends(get_db)):
    return TaskService(db)


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, service: TaskService = Depends(get_service)):

    existing_task = service.get_task_by_title(task.title)

    if existing_task:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Задача с названием '{task.title}' уже существует. Придумайте другое название."
        )

    # 2. Если всё чисто — создаем
    return service.create_task(task)


@router.get("/", response_model=List[TaskRead])
def read_tasks(
        skip: int = 0,
        limit: int = 100,
        status: Optional[str] = None,
        service: TaskService = Depends(get_service)
):
    return service.get_tasks(skip=skip, limit=limit, status=status)


@router.get("/{task_id}", response_model=TaskRead)
def read_task(task_id: int, service: TaskService = Depends(get_service)):
    task = service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.patch("/{task_id}", response_model=TaskRead)
def update_task(task_id: int, task_update: TaskUpdate, service: TaskService = Depends(get_service)):
    task = service.update_task(task_id, task_update)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}")
def delete_task(task_id: int, service: TaskService = Depends(get_service)):
    success = service.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"ok": True}