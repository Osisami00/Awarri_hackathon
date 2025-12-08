from datetime import date
from typing import List, Dict

def detect_bill_alerts(bills: List[Dict], today: date = None):
    today = today or date.today()
    alerts = []
    for b in bills:
        delta = (b['due_date'] - today).days
        if delta <= 3 and delta >= 0:
            alerts.append({
                "type": "bill_due",
                "message": f"Your {b['name']} bill of ₦{b['amount']:.0f} is due in {delta} days."
            })
    return alerts

def detect_spike_alerts(transactions, history_avg_by_cat: Dict[str, float], factor: float = 1.3):
    """
    transactions: list of recent transaction dicts
    history_avg_by_cat: {category: avg_amount}
    """
    recent_by_cat = {}
    for t in transactions:
        if t['type']!='debit':
            continue
        recent_by_cat.setdefault(t['category'], 0.0)
        recent_by_cat[t['category']] += t['amount']

    alerts = []
    for cat, recent in recent_by_cat.items():
        avg = history_avg_by_cat.get(cat, 0.0)
        if avg and recent > avg * factor:
            alerts.append({
                "type": "overspend",
                "category": cat,
                "message": f"You have spent {recent:.0f} on {cat} — that's more than usual."
            })
    return alerts
