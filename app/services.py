from sqlalchemy.orm import Session
from app.repositories import TaskRepository
from app.schemas import TaskCreate, TaskUpdate

class TaskService:
    def __init__(self, db: Session):
        self.repository = TaskRepository(db)

    def get_tasks(self, skip: int = 0, limit: int = 100, status: str = None):
        return self.repository.get_tasks(skip, limit, status)

    def get_task(self, task_id: int):
        return self.repository.get_task(task_id)

    def get_task_by_title(self, title: str):
        return self.repository.get_task_by_title(title)

    def create_task(self, task: TaskCreate):
        return self.repository.create_task(task)

    def update_task(self, task_id: int, task_update: TaskUpdate):
        return self.repository.update_task(task_id, task_update)

    def delete_task(self, task_id: int):
        return self.repository.delete_task(task_id)