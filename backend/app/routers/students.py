from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/api/students", tags=["students"])


@router.get("/", response_model=schemas.StudentListResponse)
def read_students(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=1000),
    name: Optional[str] = None,
    min_age: Optional[int] = Query(None, ge=0),
    max_age: Optional[int] = Query(None, ge=0),
    db: Session = Depends(get_db),
):
    skip = (page - 1) * page_size
    total, students = crud.get_students(
        db, skip=skip, limit=page_size, name=name, min_age=min_age, max_age=max_age
    )
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": students,
    }


@router.get("/{student_id}", response_model=schemas.Student)
def read_student(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.get_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student


@router.post("/", response_model=schemas.Student)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db=db, student=student)


@router.put("/{student_id}", response_model=schemas.Student)
def update_student(
    student_id: int, student: schemas.StudentUpdate, db: Session = Depends(get_db)
):
    db_student = crud.update_student(db, student_id=student_id, student=student)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student


@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.delete_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}


@router.get("/{student_id}/enrollments")
def get_student_enrollments(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.get_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    enrollments = crud.get_student_enrollments(db, student_id=student_id)
    return enrollments
