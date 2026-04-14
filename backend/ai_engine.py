"""
EduFin AI - Core Analysis Engine
Combines rule-based logic + statistical models for placement & financial risk
"""
import math
from typing import Dict, List, Tuple

class PlacementPredictor:
    """Predicts placement probability using weighted scoring model"""

    WEIGHTS = {
        "cgpa": 0.25,
        "skills": 0.20,
        "internships": 0.20,
        "projects": 0.15,
        "certifications": 0.10,
        "branch_demand": 0.10,
    }

    BRANCH_DEMAND = {
        "CSE": 0.95, "IT": 0.90, "ECE": 0.80, "EEE": 0.75,
        "MECH": 0.65, "CIVIL": 0.55, "CHEM": 0.60, "OTHER": 0.60
    }

    HIGH_DEMAND_SKILLS = [
        "python", "java", "javascript", "react", "node", "sql", "ml",
        "deep learning", "cloud", "aws", "docker", "kubernetes", "data science",
        "flutter", "android", "ios", "devops", "cybersecurity"
    ]

    def score_cgpa(self, cgpa: float) -> float:
        if cgpa >= 9.0: return 1.0
        elif cgpa >= 8.0: return 0.85
        elif cgpa >= 7.0: return 0.70
        elif cgpa >= 6.0: return 0.50
        elif cgpa >= 5.0: return 0.30
        return 0.10

    def score_skills(self, skills: List[str]) -> float:
        matched = sum(1 for s in skills if any(hs in s.lower() for hs in self.HIGH_DEMAND_SKILLS))
        total = len(skills) if skills else 0
        if total == 0: return 0.1
        base = min(matched / 5, 1.0)
        variety_bonus = min(total / 8, 0.2)
        return min(base + variety_bonus, 1.0)

    def score_internships(self, count: int) -> float:
        return min(count * 0.35, 1.0)

    def score_projects(self, count: int) -> float:
        return min(count * 0.20, 1.0)

    def score_certifications(self, count: int) -> float:
        return min(count * 0.25, 1.0)

    def predict(self, user_data: dict) -> dict:
        branch = user_data.get("branch", "OTHER").upper()
        branch_score = self.BRANCH_DEMAND.get(branch, 0.60)

        scores = {
            "cgpa": self.score_cgpa(user_data.get("cgpa", 0)),
            "skills": self.score_skills(user_data.get("skills", [])),
            "internships": self.score_internships(user_data.get("internships", 0)),
            "projects": self.score_projects(user_data.get("projects", 0)),
            "certifications": self.score_certifications(user_data.get("certifications", 0)),
            "branch_demand": branch_score,
        }

        weighted = sum(scores[k] * self.WEIGHTS[k] for k in scores)
        base_prob = min(weighted, 0.95)

        # Time-based decay for longer windows
        prob_3m = round(base_prob * 0.65, 2)
        prob_6m = round(base_prob * 0.82, 2)
        prob_12m = round(min(base_prob * 1.05, 0.97), 2)

        # Expected salary estimation
        salary_base = self._estimate_salary(user_data, base_prob)

        return {
            "placement_probability": {
                "3_months": prob_3m,
                "6_months": prob_6m,
                "12_months": prob_12m,
            },
            "expected_salary": salary_base,
            "score_breakdown": scores,
            "placement_score": round(base_prob * 100, 1),
            "explanation": self._explain(scores, user_data),
        }

    def _estimate_salary(self, user_data: dict, prob: float) -> dict:
        branch = user_data.get("branch", "OTHER").upper()
        base_salaries = {
            "CSE": 600000, "IT": 550000, "ECE": 450000, "EEE": 400000,
            "MECH": 380000, "CIVIL": 350000, "CHEM": 370000, "OTHER": 380000
        }
        base = base_salaries.get(branch, 380000)
        cgpa_mult = 0.8 + (user_data.get("cgpa", 7) - 5) * 0.05
        skill_bonus = len(user_data.get("skills", [])) * 15000
        internship_bonus = user_data.get("internships", 0) * 40000

        low = int((base + skill_bonus + internship_bonus) * cgpa_mult * 0.85)
        mid = int((base + skill_bonus + internship_bonus) * cgpa_mult)
        high = int((base + skill_bonus + internship_bonus) * cgpa_mult * 1.35)

        return {"low": low, "mid": mid, "high": high, "currency": "INR"}

    def _explain(self, scores: dict, user_data: dict) -> List[dict]:
        explanations = []
        if scores["cgpa"] < 0.7:
            explanations.append({"factor": "CGPA", "impact": "negative", "message": f"Your CGPA of {user_data.get('cgpa')} is below competitive threshold. Aim for 7.5+"})
        else:
            explanations.append({"factor": "CGPA", "impact": "positive", "message": f"Strong CGPA of {user_data.get('cgpa')} boosts placement probability"})

        if scores["skills"] < 0.5:
            explanations.append({"factor": "Skills", "impact": "negative", "message": "Add in-demand tech skills (Python, React, Cloud) to improve placement chances"})
        else:
            explanations.append({"factor": "Skills", "impact": "positive", "message": "Good skill set with industry-relevant technologies"})

        if scores["internships"] < 0.35:
            explanations.append({"factor": "Internships", "impact": "negative", "message": "No/few internships detected. Even 1 internship boosts placement by ~35%"})

        if scores["projects"] < 0.4:
            explanations.append({"factor": "Projects", "impact": "negative", "message": "Build 3-5 strong GitHub projects to demonstrate practical skills"})

        return explanations


class FinancialRiskAnalyzer:
    """Analyzes financial health and generates risk score"""

    def analyze(self, user_data: dict) -> dict:
        income = user_data.get("monthly_income", 0)
        expenses = user_data.get("monthly_expenses", 0)
        savings = user_data.get("savings", 0)
        loan_emi = user_data.get("loan_emi", 0)
        loan_amount = user_data.get("loan_amount", 0)

        scores = {}
        risk_flags = []

        # Savings ratio
        if income > 0:
            savings_ratio = (income - expenses) / income
            scores["savings_ratio"] = max(0, savings_ratio)
            if savings_ratio < 0.1:
                risk_flags.append({"flag": "Low Savings Rate", "severity": "high", "message": "You're saving less than 10% of income. Target 20-30%."})
            elif savings_ratio < 0.2:
                risk_flags.append({"flag": "Moderate Savings", "severity": "medium", "message": "Savings rate is okay but aim for 25%+ for financial security."})
        else:
            scores["savings_ratio"] = 0
            risk_flags.append({"flag": "No Income", "severity": "high", "message": "No income recorded. Track income sources to get accurate analysis."})

        # EMI to income ratio
        if income > 0 and loan_emi > 0:
            emi_ratio = loan_emi / income
            scores["emi_burden"] = 1 - min(emi_ratio, 1.0)
            if emi_ratio > 0.5:
                risk_flags.append({"flag": "High EMI Burden", "severity": "high", "message": f"EMI is {emi_ratio*100:.0f}% of income. This is dangerously high (safe limit: <40%)."})
            elif emi_ratio > 0.35:
                risk_flags.append({"flag": "Moderate EMI", "severity": "medium", "message": f"EMI at {emi_ratio*100:.0f}% of income. Try to refinance or prepay."})
        else:
            scores["emi_burden"] = 1.0

        # Emergency fund check (3-6 months expenses)
        emergency_fund_needed = expenses * 6
        if savings < emergency_fund_needed * 0.5:
            risk_flags.append({"flag": "No Emergency Fund", "severity": "high", "message": f"You need ₹{emergency_fund_needed:,.0f} emergency fund (6 months expenses). Start building it."})
            scores["emergency_fund"] = savings / emergency_fund_needed if emergency_fund_needed > 0 else 0
        else:
            scores["emergency_fund"] = min(savings / emergency_fund_needed, 1.0)

        # Spending pattern
        if income > 0:
            expense_ratio = expenses / income
            if expense_ratio > 0.9:
                risk_flags.append({"flag": "Overspending", "severity": "high", "message": "Spending 90%+ of income. Apply 50/30/20 rule immediately."})
            scores["spending_control"] = max(0, 1 - expense_ratio)
        else:
            scores["spending_control"] = 0.5

        financial_score = sum(scores.values()) / len(scores) * 100

        return {
            "financial_score": round(financial_score, 1),
            "score_breakdown": scores,
            "risk_flags": risk_flags,
            "risk_level": self._risk_level(financial_score),
            "monthly_surplus": max(income - expenses - loan_emi, 0),
            "financial_health": self._financial_health_summary(financial_score, risk_flags),
        }

    def _risk_level(self, score: float) -> str:
        if score >= 75: return "LOW"
        elif score >= 50: return "MEDIUM"
        elif score >= 25: return "HIGH"
        return "CRITICAL"

    def _financial_health_summary(self, score: float, flags: list) -> str:
        if score >= 75:
            return "Excellent financial health. You're managing money wisely with good savings habits."
        elif score >= 50:
            return "Moderate financial health. Some areas need improvement, especially savings and EMI management."
        elif score >= 25:
            return "Poor financial health. Immediate action needed to reduce expenses and build savings."
        return "Critical financial situation. Seek financial counseling and restructure your budget immediately."


class CombinedRiskEngine:
    """Combines placement and financial risk into unified score"""

    def __init__(self):
        self.placement_predictor = PlacementPredictor()
        self.financial_analyzer = FinancialRiskAnalyzer()

    def analyze(self, user_data: dict) -> dict:
        placement = self.placement_predictor.predict(user_data)
        financial = self.financial_analyzer.analyze(user_data)

        # Combined score: 60% placement + 40% financial
        placement_norm = placement["placement_score"]
        financial_norm = financial["financial_score"]
        combined = round(placement_norm * 0.6 + financial_norm * 0.4, 1)

        return {
            "placement_analysis": placement,
            "financial_analysis": financial,
            "combined_risk_score": combined,
            "combined_risk_level": self._combined_level(combined),
            "priority_actions": self._priority_actions(placement, financial),
        }

    def _combined_level(self, score: float) -> str:
        if score >= 75: return "LOW RISK"
        elif score >= 55: return "MODERATE RISK"
        elif score >= 35: return "HIGH RISK"
        return "CRITICAL RISK"

    def _priority_actions(self, placement: dict, financial: dict) -> List[dict]:
        actions = []
        p_score = placement["placement_score"]
        f_score = financial["financial_score"]

        if p_score < 50:
            actions.append({"priority": 1, "category": "Career", "action": "Start applying for internships immediately — 2+ internships doubles your placement rate", "impact": "HIGH"})
        if p_score < 70:
            actions.append({"priority": 2, "category": "Skills", "action": "Complete one certification in Python/Cloud/ML in next 30 days", "impact": "HIGH"})
        if f_score < 50:
            actions.append({"priority": 1, "category": "Finance", "action": "Cut discretionary expenses by 20% and redirect to emergency fund", "impact": "HIGH"})
        if financial.get("monthly_surplus", 0) < 2000:
            actions.append({"priority": 2, "category": "Finance", "action": "Increase monthly savings — start with ₹500 SIP in liquid mutual fund", "impact": "MEDIUM"})

        actions.append({"priority": 3, "category": "Career", "action": "Build 2 portfolio projects on GitHub this semester", "impact": "MEDIUM"})
        return sorted(actions, key=lambda x: x["priority"])