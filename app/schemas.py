from pydantic import BaseModel
from enum import Enum
from datetime import date
from typing import Optional

class RecordType(str, Enum):
    income = "income"
    expense = "expense"

class User(BaseModel):
    name: str
    age: int
    role: str

class FinancialRecord(BaseModel):
    amount : float
    record_type : RecordType
    category: str
    date: date
    notes: Optional[str]= None