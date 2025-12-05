
from app.db import models
from app.core.security import hash_password, verify_password, create_access_token
from sqlalchemy.orm import Session

def create_user(db: Session, user_in):
    hashed = hash_password(user_in.password)
    user = models.User(full_name=user_in.full_name, phone=user_in.phone, email=user_in.email, password_hash=hashed)
    db.add(user)
    db.flush()
    # create wallet row for user
    wallet = models.Wallet(user_id=user.id, balance=0.00)
    db.add(wallet)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, login_in):
    user = db.query(models.User).filter(models.User.phone == login_in.phone).first()
    if not user:
        return None
    if not verify_password(login_in.password, user.password_hash):
        return None
    token = create_access_token({"sub": user.id})
    return {"user": user, "token": token}
