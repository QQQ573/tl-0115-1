from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/api/camps", tags=["camps"])


@router.get("/", response_model=schemas.CampListResponse)
def read_camps(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=500),
    camp_type: Optional[str] = None,
    name: Optional[str] = None,
    db: Session = Depends(get_db),
):
    skip = (page - 1) * page_size
    total, camps = crud.get_camps(
        db, skip=skip, limit=page_size, camp_type=camp_type, name=name
    )
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": camps,
    }


@router.get("/{camp_id}", response_model=schemas.Camp)
def read_camp(camp_id: int, db: Session = Depends(get_db)):
    db_camp = crud.get_camp(db, camp_id=camp_id)
    if db_camp is None:
        raise HTTPException(status_code=404, detail="Camp not found")
    return db_camp


@router.post("/", response_model=schemas.Camp)
def create_camp(camp: schemas.CampCreate, db: Session = Depends(get_db)):
    return crud.create_camp(db=db, camp=camp)


@router.put("/{camp_id}", response_model=schemas.Camp)
def update_camp(
    camp_id: int, camp: schemas.CampUpdate, db: Session = Depends(get_db)
):
    db_camp = crud.update_camp(db, camp_id=camp_id, camp=camp)
    if db_camp is None:
        raise HTTPException(status_code=404, detail="Camp not found")
    return db_camp


@router.delete("/{camp_id}")
def delete_camp(camp_id: int, db: Session = Depends(get_db)):
    db_camp = crud.delete_camp(db, camp_id=camp_id)
    if db_camp is None:
        raise HTTPException(status_code=404, detail="Camp not found")
    return {"message": "Camp deleted successfully"}
