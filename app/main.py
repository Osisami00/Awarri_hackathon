from fastapi import FastAPI, HTTPException
from app.schemas import UserPayload
from app.services.summary_engine import build_summary
from app.services.priority_engine import generate_priorities
from app.services.alerts_engine import detect_bill_alerts, detect_spike_alerts
from app.services.investment_engine import basic_investment_suggestion
from app.services.market_brief_engine import get_market_brief

app = FastAPI(title="KudiPAL AI Service")

@app.post("/ai/summary")
async def ai_summary(payload: UserPayload):
    try:
        result = await build_summary(payload.dict())
        return {"status": "ok", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ai/priorities")
async def ai_priorities(payload: UserPayload):
    try:
        result = await generate_priorities(payload.dict())
        return {"status": "ok", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ai/invest")
async def ai_invest(payload: UserPayload):
    available_balance = payload.dict().get("available_balance", 0.0)
    suggestion = basic_investment_suggestion(available_balance, payload.income, payload.risk_level)
    return {"status": "ok", "data": suggestion}

@app.post("/ai/alerts")
async def ai_alerts(payload: UserPayload):
    transactions = [t.dict() for t in payload.transactions]
    recent = transactions  # adapt as needed
    history_avg = {}  # call DB if you have historical data
    alerts = detect_spike_alerts(recent, history_avg) + detect_bill_alerts(payload.dict().get("bills", []))
    return {"status": "ok", "data": alerts}

@app.post("/ai/market_brief")
async def ai_brief(payload: UserPayload = None):
    context = payload.dict() if payload else {}
    brief = await get_market_brief(context)
    return {"status": "ok", "data": brief}
