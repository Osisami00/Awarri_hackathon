
from fastapi import FastAPI
from app.wallet.routes import router as wallet_router
from app.users.routes import router as users_router
from app.transactions.routes import router as tx_router

app = FastAPI(title="Airtime-Data-Betting API")

app.include_router(users_router, prefix="/users", tags=["Users"])
app.include_router(wallet_router, prefix="/wallet", tags=["Wallet"])
app.include_router(tx_router, prefix="/transactions", tags=["Transactions"])

@app.get('/ping')
def ping():
    return {"status": "ok"}
