
import os
import requests

PAYSTACK_SECRET = os.getenv("PAYSTACK_SECRET_KEY", "")
BASE_URL = "https://api.paystack.co"
headers = {
    "Authorization": f"Bearer {PAYSTACK_SECRET}",
    "Content-Type": "application/json"
}

def resolve_account_number(account_number: str, bank_code: str):
    url = f"{BASE_URL}/bank/resolve?account_number={account_number}&bank_code={bank_code}"
    r = requests.get(url, headers=headers)
    return r.json()

def create_recipient(name: str, account_number: str, bank_code: str):
    url = f"{BASE_URL}/transferrecipient"
    body = {
        "type": "nuban",
        "name": name,
        "account_number": account_number,
        "bank_code": bank_code,
        "currency": "NGN"
    }
    r = requests.post(url, json=body, headers=headers)
    return r.json()

def initiate_transfer(amount: float, reason: str, recipient_code: str):
    url = f"{BASE_URL}/transfer"
    body = {
        "source": "balance",
        "amount": int(amount * 100),
        "recipient": recipient_code,
        "reason": reason
    }
    r = requests.post(url, json=body, headers=headers)
    return r.json()

def verify_transfer(transfer_id: str):
    url = f"{BASE_URL}/transfer/{transfer_id}"
    r = requests.get(url, headers=headers)
    return r.json()
