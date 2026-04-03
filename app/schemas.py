from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date
from .models import RoleEnum, RecordTypeEnum

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str
    role: Optional[RoleEnum] = RoleEnum.viewer

class UserResponse(UserBase):
    id: int
    role: RoleEnum
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class RecordBase(BaseModel):
    amount: float = Field(..., gt=0, description="Amount must be positive")
    type: RecordTypeEnum
    category: str
    date: date
    notes: Optional[str] = None

class RecordCreate(RecordBase):
    pass

class RecordUpdate(BaseModel):
    amount: Optional[float] = Field(None, gt=0)
    type: Optional[RecordTypeEnum] = None
    category: Optional[str] = None
    date: Optional[date] = None
    notes: Optional[str] = None

class RecordResponse(RecordBase):
    id: int
    owner_id: int

    class Config:
        from_attributes = True

class SummaryResponse(BaseModel):
    total_income: float
    total_expense: float
    current_balance: float
    category_breakdown: dict
    monthly_totals: dict
