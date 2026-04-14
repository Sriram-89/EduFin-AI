"""
Loan Recommendation Engine
Suggests best loans based on user profile, EMI calculator, smart purchase advisor
"""
from typing import List, Dict

LOAN_DATABASE = [
    {
        "id": "sbi_edu_001",
        "bank": "State Bank of India",
        "type": "Education Loan",
        "interest_rate": 8.15,
        "max_amount": 1500000,
        "min_amount": 50000,
        "tenure_years": [5, 7, 10, 15],
        "processing_fee": 0,
        "eligibility": {"min_cgpa": 5.0, "co_applicant": True},
        "features": ["No collateral up to 7.5L", "Moratorium till placement + 1yr", "Tax benefit u/s 80E"],
        "repayment_start": "After 12 months of graduation",
        "logo": "🏦",
        "rating": 4.5,
    },
    {
        "id": "hdfc_edu_001",
        "bank": "HDFC Credila",
        "type": "Education Loan",
        "interest_rate": 9.50,
        "max_amount": 5000000,
        "min_amount": 100000,
        "tenure_years": [5, 7, 10, 12, 15],
        "processing_fee": 0.5,
        "eligibility": {"min_cgpa": 6.0, "co_applicant": True},
        "features": ["Fast approval in 72hrs", "Up to 100% financing", "Covers living expenses"],
        "repayment_start": "After 6 months of graduation",
        "logo": "🏛",
        "rating": 4.3,
    },
    {
        "id": "axis_edu_001",
        "bank": "Axis Bank",
        "type": "Education Loan",
        "interest_rate": 13.70,
        "max_amount": 7500000,
        "min_amount": 50000,
        "tenure_years": [5, 10, 15],
        "processing_fee": 0,
        "eligibility": {"min_cgpa": 5.5, "co_applicant": False},
        "features": ["No collateral up to 40L", "Flexible repayment", "Covers study abroad"],
        "repayment_start": "After graduation",
        "logo": "🏧",
        "rating": 4.0,
    },
    {
        "id": "avanse_edu_001",
        "bank": "Avanse Financial",
        "type": "Education Loan",
        "interest_rate": 10.50,
        "max_amount": 6000000,
        "min_amount": 100000,
        "tenure_years": [5, 7, 10, 15],
        "processing_fee": 1.0,
        "eligibility": {"min_cgpa": 5.0, "co_applicant": False},
        "features": ["Specialised for tech courses", "AI-based approval", "Digital process"],
        "repayment_start": "After 12 months of graduation",
        "logo": "💳",
        "rating": 4.1,
    },
    {
        "id": "pnb_edu_001",
        "bank": "Punjab National Bank",
        "type": "Education Loan",
        "interest_rate": 8.55,
        "max_amount": 1500000,
        "min_amount": 50000,
        "tenure_years": [5, 7, 10],
        "processing_fee": 0,
        "eligibility": {"min_cgpa": 5.0, "co_applicant": True},
        "features": ["Lower rates for girls (0.5% concession)", "Government scheme", "Priority sector"],
        "repayment_start": "After 1 year of graduation",
        "logo": "🏦",
        "rating": 4.2,
    },
]

SMART_PURCHASES = {
    "laptop": [
        {"name": "Lenovo IdeaPad Slim 5", "price": 52000, "category": "budget", "specs": "Ryzen 5, 16GB RAM, 512GB SSD", "score": 9.2, "discount": "10% on HDFC/SBI cards"},
        {"name": "HP Pavilion 15", "price": 65000, "category": "mid_range", "specs": "Intel i5 12th Gen, 16GB, 512GB SSD", "score": 8.8, "discount": "Amazon Prime 8% off"},
        {"name": "ASUS VivoBook 16X", "price": 75000, "category": "premium", "specs": "Intel i7, 16GB, 1TB SSD", "score": 9.0, "discount": "No Cost EMI on Flipkart"},
    ],
    "bike": [
        {"name": "Honda Activa 6G", "price": 75000, "category": "scooter", "specs": "110cc, 45kmpl, BS6", "score": 9.5, "discount": "₹5000 exchange bonus"},
        {"name": "TVS Jupiter", "price": 75000, "category": "scooter", "specs": "110cc, 50kmpl, BS6", "score": 9.2, "discount": "₹3000 cashback HDFC"},
        {"name": "Royal Enfield Meteor 350", "price": 210000, "category": "premium", "specs": "350cc, 36kmpl, Bluetooth", "score": 8.7, "discount": "No Cost EMI 24 months"},
        {"name": "Bajaj Pulsar N160", "price": 120000, "category": "mid_range", "specs": "160cc, 45kmpl, CBS", "score": 9.0, "discount": "₹2000 off SBI card"},
    ],
    "phone": [
        {"name": "Redmi Note 13 Pro", "price": 25000, "category": "budget", "specs": "200MP cam, 5100mAh, 67W", "score": 9.3, "discount": "₹2000 exchange offer"},
        {"name": "OnePlus Nord CE4", "price": 30000, "category": "mid_range", "specs": "Snapdragon 7s Gen 3, 100W", "score": 9.0, "discount": "₹3000 bank offer"},
        {"name": "Samsung Galaxy S24 FE", "price": 54000, "category": "premium", "specs": "Exynos 2400e, AI features", "score": 8.8, "discount": "10% ICICI card"},
    ],
}


def calculate_emi(principal: float, annual_rate: float, tenure_months: int) -> dict:
    r = annual_rate / (12 * 100)
    if r == 0:
        emi = principal / tenure_months
    else:
        emi = principal * r * (1 + r)**tenure_months / ((1 + r)**tenure_months - 1)
    total_payment = emi * tenure_months
    total_interest = total_payment - principal
    return {
        "emi": round(emi, 2),
        "total_payment": round(total_payment, 2),
        "total_interest": round(total_interest, 2),
        "principal": principal,
        "tenure_months": tenure_months,
        "annual_rate": annual_rate,
    }


def recommend_loans(user_data: dict, loan_amount: float) -> List[dict]:
    cgpa = user_data.get("cgpa", 6.0)
    eligible_loans = [l for l in LOAN_DATABASE if l["eligibility"]["min_cgpa"] <= cgpa and l["min_amount"] <= loan_amount <= l["max_amount"]]

    results = []
    for loan in eligible_loans:
        best_tenure = 120  # 10 years default
        emi_info = calculate_emi(loan_amount, loan["interest_rate"], best_tenure)
        loan_copy = loan.copy()
        loan_copy["emi_estimate"] = emi_info
        loan_copy["loan_amount"] = loan_amount
        loan_copy["recommendation_score"] = _score_loan(loan, user_data, loan_amount)
        results.append(loan_copy)

    results.sort(key=lambda x: x["recommendation_score"], reverse=True)
    if results:
        results[0]["is_recommended"] = True
    return results


def _score_loan(loan: dict, user_data: dict, amount: float) -> float:
    score = 100
    score -= loan["interest_rate"] * 3
    score -= loan["processing_fee"] * 10
    score += loan["rating"] * 5
    if amount <= 750000 and loan["eligibility"].get("co_applicant") == False:
        score += 10
    return round(score, 1)


def smart_purchase_advisor(category: str, monthly_surplus: float, savings: float) -> dict:
    items = SMART_PURCHASES.get(category.lower(), [])
    recommendations = []

    for item in items:
        price = item["price"]
        can_afford_cash = savings >= price * 0.5
        emi_3m = calculate_emi(price, 14, 36)["emi"]
        can_afford_emi = monthly_surplus >= emi_3m * 0.4  # EMI < 40% of surplus

        recommendation = item.copy()
        recommendation["affordability"] = "🟢 Recommended" if can_afford_cash or can_afford_emi else "🔴 Wait & Save"
        recommendation["emi_option"] = emi_3m
        recommendation["financial_advice"] = _purchase_advice(item, monthly_surplus, savings)
        recommendations.append(recommendation)

    return {"category": category, "items": recommendations, "best_pick": recommendations[0] if recommendations else None}


def _purchase_advice(item: dict, surplus: float, savings: float) -> str:
    price = item["price"]
    if savings >= price:
        return f"You can buy this outright. But consider EMI to preserve emergency fund."
    elif savings >= price * 0.3:
        return f"Use ₹{price*0.3:,.0f} as down payment and take 12-18 month EMI."
    else:
        return f"Save ₹{price*0.3:,.0f} (30% down) first — takes ~{int(price*0.3/max(surplus,1))} months at current savings rate."