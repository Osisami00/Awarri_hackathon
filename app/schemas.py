from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import date

class Transaction(BaseModel):
    amount: float
    category: str
    date: date
    type: str  # 'debit' or 'credit'
    description: Optional[str] = None

class Bill(BaseModel):
    name: str
    due_date: date
    amount: float

class Budget(BaseModel):
    category: str
    limit: float

class Goal(BaseModel):
    name: str
    target_amount: float
    current_amount: float

class UserPayload(BaseModel):
    user_id: str
    income: Optional[float]
    available_balance: Optional[float] = 0.0
    risk_level: Optional[str] = "medium"   # low | medium | high

    transactions: List[Transaction]
    bills: Optional[List[Bill]] = []
    budgets: Optional[List[Budget]] = []
    goals: Optional[List[Goal]] = []
