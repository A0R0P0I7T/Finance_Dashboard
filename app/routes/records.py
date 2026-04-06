from fastapi import APIRouter, Depends
from app.schemas import FinancialRecord
from app.dependencies import get_current_user
from app.database import record_db
from typing import Optional
from app.schemas import RecordType


router = APIRouter()

@router.get("/records")
def get_records(
    record_type: Optional[RecordType] = None,
    category: Optional[str] = None,
    user = Depends(get_current_user)
):
    if not user:
        return {"error": "Not authorized"}

    filtered_records = record_db

    # Filter by type
    if record_type:
        filtered_records = [
            r for r in filtered_records
            if r["record_type"] == record_type
        ]

    # Filter by category
    if category:
        filtered_records = [
            r for r in filtered_records
            if r["category"] == category
        ]

    return filtered_records

@router.post("/records")
def create_record(record: FinancialRecord, user = Depends(get_current_user)):
    if not user or user["role"] != "admin":
        return{
            "error" : "Unauthorized"
        }

    record_dict = record.dict()
    record_dict["id"] = len(record_db) + 1

    record_db.append(record_dict)

    return {
        "message" : "Record created",
        "record" : record_dict
    }

