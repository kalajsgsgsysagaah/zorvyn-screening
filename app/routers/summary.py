from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Dict
from .. import schemas, models, database, auth

router = APIRouter(prefix="/summary", tags=["summary"])

@router.get("/", response_model=schemas.SummaryResponse)
def get_summary(
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.require_role([models.RoleEnum.analyst.value, models.RoleEnum.admin.value]))
):
    """Analyst and Admin only: Get financial summary."""
    records = db.query(models.Record).all()
    
    total_income = sum(r.amount for r in records if r.type == models.RecordTypeEnum.income.value)
    total_expense = sum(r.amount for r in records if r.type == models.RecordTypeEnum.expense.value)
    current_balance = total_income - total_expense
    
    # Category Breakdown
    category_breakdown = {}
    for r in records:
        if r.category not in category_breakdown:
            category_breakdown[r.category] = 0
        category_breakdown[r.category] += r.amount
        
    # Monthly totals (YYYY-MM)
    monthly_totals = {}
    for r in records:
        month_key = r.date.strftime("%Y-%m")
        if month_key not in monthly_totals:
            monthly_totals[month_key] = {"income": 0.0, "expense": 0.0}
        
        monthly_totals[month_key][r.type] += r.amount
        
    return schemas.SummaryResponse(
        total_income=total_income,
        total_expense=total_expense,
        current_balance=current_balance,
        category_breakdown=category_breakdown,
        monthly_totals=monthly_totals
    )
