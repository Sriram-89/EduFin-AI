from fastapi import APIRouter
router = APIRouter()

SKILL_ROADMAPS = {
    "CSE": ["Python", "DSA", "System Design", "React/Node", "AWS Cloud", "Docker"],
    "IT": ["JavaScript", "Full Stack", "Database", "API Design", "DevOps"],
    "ECE": ["Embedded C", "IoT", "Signal Processing", "VLSI", "Python"],
    "EEE": ["Power Systems", "PLC", "SCADA", "AutoCAD Electrical", "Python"],
    "MECH": ["CAD/CAM", "FEA", "Manufacturing", "Python for Mech", "Industry 4.0"],
}

@router.post("/skills")
def skill_recommendations(data: dict):
    branch = data.get("branch", "CSE").upper()
    existing = [s.lower() for s in data.get("skills", [])]
    roadmap = SKILL_ROADMAPS.get(branch, SKILL_ROADMAPS["CSE"])
    missing = [s for s in roadmap if s.lower() not in existing]

    return {
        "branch": branch,
        "current_skills": data.get("skills", []),
        "recommended_next": missing[:3],
        "full_roadmap": roadmap,
        "resources": [
            {"skill": missing[0] if missing else "Python", "platform": "Coursera", "course": f"Complete {missing[0] if missing else 'Python'} Bootcamp", "cost": "Free audit", "duration": "8 weeks"},
            {"skill": "DSA", "platform": "LeetCode", "course": "75 Day Challenge", "cost": "Free", "duration": "75 days"},
            {"skill": "Cloud", "platform": "AWS", "course": "AWS Cloud Practitioner", "cost": "₹4000 exam fee", "duration": "4 weeks"},
        ]
    }

@router.post("/financial-plan")
def financial_plan(data: dict):
    income = data.get("monthly_income", 0)
    expenses = data.get("monthly_expenses", 0)
    savings = data.get("savings", 0)

    surplus = income - expenses
    plan = {
        "50_rule": {"needs": income * 0.50, "wants": income * 0.30, "savings": income * 0.20},
        "emergency_fund_target": expenses * 6,
        "emergency_fund_current": savings,
        "months_to_emergency_fund": int((expenses * 6 - savings) / max(surplus * 0.5, 1)),
        "sip_suggestion": max(surplus * 0.2, 500),
        "monthly_plan": [
            {"week": 1, "action": "Track every rupee spent — use Walnut or Money Manager app"},
            {"week": 2, "action": "Cancel unused subscriptions. Review food delivery spend"},
            {"week": 3, "action": f"Auto-transfer ₹{int(surplus*0.2):,} to savings on salary day"},
            {"week": 4, "action": "Review budget vs actuals and adjust for next month"},
        ]
    }
    return plan