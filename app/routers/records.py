from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from .. import schemas, models, database, auth

router = APIRouter(prefix="/records", tags=["records"])

@router.post("/", response_model=schemas.RecordResponse, status_code=status.HTTP_201_CREATED)
def create_record(
    record: schemas.RecordCreate, 
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_role([models.RoleEnum.admin.value]))
):
    """Admin only: Create a financial record."""
    new_record = models.Record(**record.model_dump(), owner_id=current_user.id)
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record

@router.get("/", response_model=List[schemas.RecordResponse])
def get_records(
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user),
    skip: int = 0,
    limit: int = 100,
    type: Optional[models.RecordTypeEnum] = None,
    category: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None
):
    """All users: View records with optional filters."""
    query = db.query(models.Record)
    
    if type:
        query = query.filter(models.Record.type == type.value)
    if category:
        query = query.filter(models.Record.category == category)
    if start_date:
        query = query.filter(models.Record.date >= start_date)
    if end_date:
        query = query.filter(models.Record.date <= end_date)
        
    records = query.order_by(models.Record.date.desc()).offset(skip).limit(limit).all()
    return records

@router.get("/{record_id}", response_model=schemas.RecordResponse)
def get_record(
    record_id: int, 
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    """All users: Get a specific record by ID."""
    record = db.query(models.Record).filter(models.Record.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record

@router.put("/{record_id}", response_model=schemas.RecordResponse)
def update_record(
    record_id: int, 
    record_update: schemas.RecordUpdate, 
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_role([models.RoleEnum.admin.value]))
):
    """Admin only: Update an existing record."""
    record = db.query(models.Record).filter(models.Record.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    update_data = record_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(record, key, value)
    
    db.commit()
    db.refresh(record)
    return record

@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_record(
    record_id: int, 
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_role([models.RoleEnum.admin.value]))
):
    """Admin only: Delete a record."""
    record = db.query(models.Record).filter(models.Record.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    db.delete(record)
    db.commit()
    return
