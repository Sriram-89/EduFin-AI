from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
import sys
sys.path.append('..')
from loan_service import recommend_loans, calculate_emi, smart_purchase_advisor

router = APIRouter()

class LoanRequest(BaseModel):
    cgpa: float = 7.0
    monthly_income: float = 0
    savings: float = 0
    loan_amount: float = 500000

class EMIRequest(BaseModel):
    principal: float
    annual_rate: float
    tenure_months: int

class PurchaseRequest(BaseModel):
    category: str
    monthly_surplus: float
    savings: float

@router.post("/recommend")
def get_loan_recommendations(request: LoanRequest):
    return recommend_loans(request.dict(), request.loan_amount)

@router.post("/emi")
def get_emi(request: EMIRequest):
    return calculate_emi(request.principal, request.annual_rate, request.tenure_months)

@router.post("/smart-purchase")
def get_smart_purchase(request: PurchaseRequest):
    return smart_purchase_advisor(request.category, request.monthly_surplus, request.savings)