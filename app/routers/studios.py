from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas

router = APIRouter()

@router.get("", response_model=List[schemas.StudioResponse])
def get_studios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Studio).offset(skip).limit(limit).all()

@router.post("", response_model=schemas.StudioResponse)
def create_studio(studio: schemas.StudioCreate, db: Session = Depends(get_db)):
    db_studio = models.Studio(**studio.dict())
    db.add(db_studio)
    db.commit()
    db.refresh(db_studio)
    return db_studio

@router.get("/{studio_id}", response_model=schemas.StudioResponse)
def get_studio(studio_id: int, db: Session = Depends(get_db)):
    studio = db.query(models.Studio).filter(models.Studio.id == studio_id).first()
    if not studio:
        raise HTTPException(status_code=404, detail="Studio not found")
    return studio
