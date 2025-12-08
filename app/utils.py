from collections import defaultdict
from statistics import mean
from datetime import date, timedelta

def sum_by_category(transactions):
    totals = defaultdict(float)
    for t in transactions:
        totals[t['category']] += t['amount'] if t['type']=='debit' else 0
    return dict(totals)

def last_n_days_transactions(transactions, days=7, today=None):
    today = today or date.today()
    cutoff = today - timedelta(days=days-1)
    return [t for t in transactions if t['date'] >= cutoff]

def avg_spending_per_category(transactions, days=30):
    totals = defaultdict(float)
    counts = defaultdict(int)  # number of days or occurrences; simple average per bucket use-case
    for t in transactions:
        totals[t['category']] += t['amount'] if t['type']=='debit' else 0
    # naive average: total/1 (you can refine with actual historical days)
    return {k: totals[k] for k in totals}
