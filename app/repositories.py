from sqlalchemy.orm import Session
from app.models import Task
from app.schemas import TaskCreate, TaskUpdate


class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_tasks(self, skip: int = 0, limit: int = 100, status: str = None):
        query = self.db.query(Task)
        if status:
            query = query.filter(Task.status == status)
        return query.offset(skip).limit(limit).all()

    def get_task(self, task_id: int):
        return self.db.query(Task).filter(Task.id == task_id).first()

    def get_task_by_title(self, title: str):
        return self.db.query(Task).filter(Task.title == title).first()

    def create_task(self, task: TaskCreate):
        db_task = Task(**task.model_dump())
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def update_task(self, task_id: int, task_update: TaskUpdate):
        db_task = self.get_task(task_id)
        if not db_task:
            return None

        update_data = task_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_task, key, value)

        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def delete_task(self, task_id: int):
        db_task = self.get_task(task_id)
        if not db_task:
            return False

        self.db.delete(db_task)
        self.db.commit()
        return True