import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, StaticPool
from sqlalchemy.orm import sessionmaker

# Сначала импортируем Base и приложение
from app.main import app
from app.database import Base, get_db
from app.models import Task

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


# Тесты

def test_create_task():
    """Тест эндпоинта создания задачи (POST /tasks/)"""
    response = client.post(
        "/tasks/",
        json={"title": "Test Task", "description": "Testing FastAPI", "status": "new"}
    )
    assert response.status_code == 200, f"Error: {response.text}"

    data = response.json()
    assert data["title"] == "Test Task"
    assert "id" in data


def test_read_tasks():
    """Тест эндпоинта получения списка задач (GET /tasks/)"""
    client.post(
        "/tasks/",
        json={"title": "Task 2", "status": "in_progress"}
    )

    response = client.get("/tasks/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert data[-1]["title"] == "Task 2"