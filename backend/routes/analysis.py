from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import sys
sys.path.append('..')
from ai_engine import CombinedRiskEngine
from database import get_db, RiskScore
from sqlalchemy.orm import Session
import datetime

router = APIRouter()
engine = CombinedRiskEngine()

class AnalysisRequest(BaseModel):
    name: str
    age: int = 21
    college: str = ""
    branch: str = "CSE"
    cgpa: float = 7.0
    skills: List[str] = []
    internships: int = 0
    projects: int = 0
    certifications: int = 0
    monthly_income: float = 0
    monthly_expenses: float = 0
    savings: float = 0
    loan_amount: float = 0
    loan_emi: float = 0

@router.post("/full")
def full_analysis(request: AnalysisRequest, db: Session = Depends(get_db)):
    user_data = request.dict()
    result = engine.analyze(user_data)

    # Save risk score
    risk_record = RiskScore(
        user_id=0,
        placement_score=result["placement_analysis"]["placement_score"],
        financial_score=result["financial_analysis"]["financial_score"],
        combined_score=result["combined_risk_score"],
        factors=result,
        calculated_at=datetime.datetime.utcnow()
    )
    db.add(risk_record)
    db.commit()

    return result

@router.post("/placement")
def placement_only(request: AnalysisRequest):
    from ai_engine import PlacementPredictor
    predictor = PlacementPredictor()
    return predictor.predict(request.dict())

@router.post("/financial")
def financial_only(request: AnalysisRequest):
    from ai_engine import FinancialRiskAnalyzer
    analyzer = FinancialRiskAnalyzer()
    return analyzer.analyze(request.dict())