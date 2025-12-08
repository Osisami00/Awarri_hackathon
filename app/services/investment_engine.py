from typing import Dict, Any

def basic_investment_suggestion(available_balance: float, income: float = None, risk_level: str = "medium"):
    """
    Simple rule-based suggestion:
    - safe: suggest 5-10%
    - medium: suggest 10-20%
    - high: 20-40%
    """
    if available_balance <= 0:
        return {"suggested_amount": 0.0, "reason": "No available balance to invest."}

    tiers = {
        "low": (0.05, 0.10),
        "medium": (0.10, 0.20),
        "high": (0.20, 0.40)
    }
    low, high = tiers.get(risk_level, tiers["medium"])
    suggested = round(available_balance * ((low + high)/2), 2)
    return {
        "suggested_amount": suggested,
        "min_pct": low,
        "max_pct": high,
        "explanation": f"Suggested {int(((low+high)/2)*100)}% of available balance for investment based on {risk_level} risk."
    }
