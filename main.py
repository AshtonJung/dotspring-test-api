from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base

from routers import auth, todo
from models import calendar_sort  # noqa: F401 - 테이블 자동 생성용

# 테이블 자동 생성
Base.metadata.create_all(bind=engine)

app = FastAPI(title="TodayAt API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(todo.router, prefix="/todo", tags=["todo"])


@app.get("/")
def root():
    return {"status": "ok", "service": "TodayAt API"}
