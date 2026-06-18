from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .database import engine, Base
from .routers import students, camps, enrollments
import os

Base.metadata.create_all(bind=engine)

app = FastAPI(title="学员档案管理系统", description="招生办学员档案与营期报名管理系统", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(students.router)
app.include_router(camps.router)
app.include_router(enrollments.router)


@app.get("/")
def root():
    return {"message": "学员档案管理系统 API", "docs": "/docs"}
