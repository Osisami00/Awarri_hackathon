
from pydantic import BaseModel

class TransferRequest(BaseModel):
    receiver_phone: str
    amount: float

class ResolveBankRequest(BaseModel):
    account_number: str
    bank_code: str

class BankTransferRequest(BaseModel):
    account_number: str
    bank_code: str
    amount: float
    reason: str
    receiver_name: str
