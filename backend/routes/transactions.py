from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Optional
from database import get_db, Transaction
from sqlalchemy.orm import Session
import datetime

router = APIRouter()

class TransactionCreate(BaseModel):
    user_id: int = 0
    category: str
    amount: float
    description: str
    transaction_type: str = "expense"

@router.post("/add")
def add_transaction(data: TransactionCreate, db: Session = Depends(get_db)):
    t = Transaction(**data.dict())
    db.add(t)
    db.commit()
    return {"message": "Transaction added", "id": t.id}

@router.get("/user/{user_id}")
def get_transactions(user_id: int, db: Session = Depends(get_db)):
    txns = db.query(Transaction).filter(Transaction.user_id == user_id).all()
    return txns

MOCK_TRANSACTIONS = [
    {"category": "Food", "amount": 3200, "type": "expense", "date": "2024-01"},
    {"category": "Transport", "amount": 800, "type": "expense", "date": "2024-01"},
    {"category": "Entertainment", "amount": 1200, "type": "expense", "date": "2024-01"},
    {"category": "Education", "amount": 500, "type": "expense", "date": "2024-01"},
    {"category": "Shopping", "amount": 2000, "type": "expense", "date": "2024-01"},
    {"category": "Internship", "amount": 8000, "type": "income", "date": "2024-01"},
]

@router.get("/mock/{user_id}")
def get_mock_transactions(user_id: int):
    return MOCK_TRANSACTIONS