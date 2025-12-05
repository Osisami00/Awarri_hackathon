
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.wallet.schemas import TransferRequest, ResolveBankRequest, BankTransferRequest
from app.wallet.services import wallet_transfer, resolve_bank, transfer_to_bank
from app.core.auth import get_current_user
from app.db.database import get_db

router = APIRouter()

@router.post("/transfer")
def transfer(data: TransferRequest, current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    return wallet_transfer(db, current_user.id, data.receiver_phone, data.amount)

@router.post("/bank/resolve")
def resolve_bank_account(data: ResolveBankRequest):
    return resolve_bank(data.account_number, data.bank_code)

@router.post("/bank/transfer")
def bank_transfer(data: BankTransferRequest, current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    return transfer_to_bank(db, current_user.id, data)
