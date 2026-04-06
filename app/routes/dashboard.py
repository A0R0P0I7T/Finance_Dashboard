from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_current_user
from app.database import record_db

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary")
def get_summary(user = Depends(get_current_user)):
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")

    total_income = 0
    total_expense = 0

    for record in record_db:
        if record["record_type"] == "income":
            total_income += record["amount"]
        else:
            total_expense += record["amount"]

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": total_income - total_expense
    }

@router.get("/categories")
def category_breakdown(user = Depends(get_current_user)):
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")

    category_data = {}

    for record in record_db:
        category = record["category"]

        if category not in category_data:
            category_data[category] = {
                "income": 0,
                "expense": 0
            }

        if record["record_type"] == "income":
            category_data[category]["income"] += record["amount"]
        else:
            category_data[category]["expense"] += record["amount"]

    return category_data


@router.get("/recent")
def recent_records(user = Depends(get_current_user)):
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")

    return record_db[-5:]

@router.get("/monthly")
def monthly_trend(user = Depends(get_current_user)):
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")

    monthly_data = {}

    for record in record_db:
        month = str(record["date"])[:7]  # YYYY-MM

        if month not in monthly_data:
            monthly_data[month] = {
                "income": 0,
                "expense": 0
            }

        if record["record_type"] == "income":
            monthly_data[month]["income"] += record["amount"]
        else:
            monthly_data[month]["expense"] += record["amount"]

    return monthly_data