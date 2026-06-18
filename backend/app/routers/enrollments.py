from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, File
from sqlalchemy.orm import Session
from typing import Optional
import os
import uuid
from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/api/enrollments", tags=["enrollments"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.get("/", response_model=schemas.EnrollmentListResponse)
def read_enrollments(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=500),
    camp_id: Optional[int] = None,
    student_id: Optional[int] = None,
    payment_status: Optional[str] = None,
    db: Session = Depends(get_db),
):
    skip = (page - 1) * page_size
    total, enrollments = crud.get_enrollments(
        db,
        skip=skip,
        limit=page_size,
        camp_id=camp_id,
        student_id=student_id,
        payment_status=payment_status,
    )
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": enrollments,
    }


@router.get("/{enrollment_id}", response_model=schemas.Enrollment)
def read_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    db_enrollment = crud.get_enrollment(db, enrollment_id=enrollment_id)
    if db_enrollment is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return db_enrollment


@router.post("/", response_model=schemas.Enrollment)
def create_enrollment(enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    return crud.create_enrollment(db=db, enrollment=enrollment)


@router.put("/{enrollment_id}", response_model=schemas.Enrollment)
def update_enrollment(
    enrollment_id: int,
    enrollment: schemas.EnrollmentUpdate,
    db: Session = Depends(get_db),
):
    db_enrollment = crud.update_enrollment(
        db, enrollment_id=enrollment_id, enrollment=enrollment
    )
    if db_enrollment is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return db_enrollment


@router.delete("/{enrollment_id}")
def delete_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    db_enrollment = crud.delete_enrollment(db, enrollment_id=enrollment_id)
    if db_enrollment is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return {"message": "Enrollment deleted successfully"}


@router.post("/{enrollment_id}/upload-health-declaration")
async def upload_health_declaration(
    enrollment_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    db_enrollment = crud.get_enrollment(db, enrollment_id=enrollment_id)
    if db_enrollment is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")

    file_ext = os.path.splitext(file.filename)[1]
    file_name = f"{uuid.uuid4()}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, file_name)

    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)

    update_data = schemas.EnrollmentUpdate(health_declaration_file=f"/uploads/{file_name}")
    crud.update_enrollment(db, enrollment_id=enrollment_id, enrollment=update_data)

    return {"filename": file_name, "url": f"/uploads/{file_name}"}
