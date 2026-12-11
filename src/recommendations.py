from .config import HIGH_CHARGE
from .risk import risk_level

RULES = [
    (lambda r: r["MonthlyCharges"] >= HIGH_CHARGE, "Review whether a lower-cost plan is suitable", "MonthlyCharges", 3),
    (lambda r: r["TechSupport"] == "No" and r["InternetService"] != "No", "Offer technical support assistance", "TechSupport", 3),
    (lambda r: r["OnlineSecurity"] == "No" and r["InternetService"] != "No", "Explain available online security plans", "OnlineSecurity", 2),
    (lambda r: r["tenure"] <= 12, "Offer onboarding assistance and a check-in call", "tenure", 3),
    (lambda r: r["Contract"] == "Month-to-month", "Explain the benefits of a longer-term plan", "Contract", 3),
    (lambda r: r["PaymentMethod"] == "Electronic check", "Suggest automatic payment options", "PaymentMethod", 1),
]

def recommend(record, probability, contributions=None, max_actions=3):
    if risk_level(probability) == "Low":
        return ["No action needed; keep monitoring"]
    contributions = contributions or {}
    scored = []
    for condition, action, key, weight in RULES:
        if condition(record):
            push = sum(v for name, v in contributions.items() if key in name and v > 0)
            scored.append((weight + 2 * push, action))
    scored.sort(key=lambda x: -x[0])
    return [a for _, a in scored[:max_actions]] or ["Personal follow-up call to understand needs"]