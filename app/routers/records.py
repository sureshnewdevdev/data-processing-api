from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/records", tags=["records"])


@router.post("/", response_model=schemas.DataRecordRead, status_code=201)
def create_record(record: schemas.DataRecordCreate, db: Session = Depends(get_db)):
    db_record = models.DataRecord(**record.model_dump())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


@router.get("/", response_model=list[schemas.DataRecordRead])
def list_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return (
        db.query(models.DataRecord)
        .order_by(models.DataRecord.id)
        .offset(skip)
        .limit(limit)
        .all()
    )


@router.get("/{record_id}", response_model=schemas.DataRecordRead)
def get_record(record_id: int, db: Session = Depends(get_db)):
    record = db.query(models.DataRecord).filter(models.DataRecord.id == record_id).first()
    if record is None:
        raise HTTPException(status_code=404, detail="Record not found")
    return record
