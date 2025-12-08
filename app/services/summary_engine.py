from .alerts_engine import detect_bill_alerts, detect_spike_alerts
from .investment_engine import basic_investment_suggestion
from ..utils.awari_client import AwariClient
from ..utils import sum_by_category, last_n_days_transactions
from datetime import date

import asyncio

awari = AwariClient()

async def build_summary(payload: dict):
    """
    payload: dict conforms to UserPayload schema
    returns: dict with summary, insights, priorities
    """
    # Basic rule-based stats:
    transactions = [t for t in payload.get("transactions", [])]
    today = date.today()
    recent = last_n_days_transactions(transactions, days=7, today=today)
    totals = sum_by_category(recent)
    history_avg = {}  # optionally: fetch from DB or compute from more history
    # alert generation:
    bill_alerts = detect_bill_alerts(payload.get("bills", []), today=today)
    spike_alerts = detect_spike_alerts(recent, history_avg)
    alerts = bill_alerts + spike_alerts

    # Investment suggestion using rule-based function
    available = payload.get("available_balance", 0.0) or 0.0
    invest = basic_investment_suggestion(available, payload.get("income"), payload.get("risk_level", "medium"))

    # Build LLM prompt to generate natural-language summary and prioritized advice
    prompt = PROMPT_TEMPLATES["summary"].format(
        user_id=payload.get("user_id"),
        income=payload.get("income"),
        totals=totals,
        alerts=alerts,
        invest=invest
    )

    # call LLM
    llm_text = await awari.generate(prompt, max_tokens=200)

    return {
        "summary_text": llm_text,
        "alerts": alerts,
        "investment_suggestion": invest,
        "category_totals": totals
    }
