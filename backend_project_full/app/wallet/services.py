
from sqlalchemy.orm import Session
from app.db import models
from utils.paystack import resolve_account_number, create_recipient, initiate_transfer
from decimal import Decimal

def wallet_transfer(db: Session, sender_id: int, receiver_phone: str, amount: float):
    sender_wallet = db.query(models.Wallet).filter(models.Wallet.user_id == sender_id).first()
    receiver_user = db.query(models.User).filter(models.User.phone == receiver_phone).first()
    if not receiver_user:
        return {"error": "Receiver not found"}
    receiver_wallet = db.query(models.Wallet).filter(models.Wallet.user_id == receiver_user.id).first()
    if sender_wallet.balance < Decimal(amount):
        return {"error": "Insufficient balance"}
    sender_wallet.balance -= Decimal(amount)
    receiver_wallet.balance += Decimal(amount)
    tx = models.Transaction(user_id=sender_id, type=models.TransactionType.transfer, amount=amount, status=models.TransactionStatus.success, meta={"to": receiver_phone})
    db.add(tx)
    db.commit()
    return {"message": "Transfer successful"}

def resolve_bank(account_number: str, bank_code: str):
    return resolve_account_number(account_number, bank_code)

def transfer_to_bank(db: Session, user_id: int, data):
    wallet = db.query(models.Wallet).filter(models.Wallet.user_id == user_id).first()
    if wallet.balance < data.amount:
        return {"error": "Insufficient wallet balance"}
    recipient = create_recipient(name=data.receiver_name, account_number=data.account_number, bank_code=data.bank_code)
    if not recipient.get("status"):
        return {"error": "Failed to create recipient", "detail": recipient}
    recipient_code = recipient["data"]["recipient_code"]
    response = initiate_transfer(amount=data.amount, reason=data.reason, recipient_code=recipient_code)
    if response.get("status"):
        wallet.balance -= Decimal(data.amount)
        tx = models.Transaction(user_id=user_id, type=models.TransactionType.transfer, amount=data.amount, status=models.TransactionStatus.pending, meta={"transfer_id": response['data']['id']})
        db.add(tx)
        db.commit()
    return response
