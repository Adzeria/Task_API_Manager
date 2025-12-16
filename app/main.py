import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.database import engine, Base
from app.api import tasks

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Мой Список Задач",
    description="Пробная работа для Алексея Александровича",
    version="1.0.0",
    contact={
        "name": "Андрей Адзерихо",
        "email": "adzeriho@icloud.com",
    },
)

app.include_router(tasks.router)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    print(f"🔥 Критическая ошибка: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Упс! На сервере что-то сломалось. Мы уже чиним."},
    )

@app.get("/")
def read_root():
    return {"message": "Добро пожаловать в менеджер задач API. Go to /docs for Swagger UI"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)