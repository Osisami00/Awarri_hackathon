
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.users.schemas import UserCreate, UserLogin, UserOut
from app.users.services import create_user, authenticate_user
from app.db.database import get_db

router = APIRouter()

@router.post("/register", response_model=UserOut)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    user = create_user(db, user_in)
    return user

@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    auth = authenticate_user(db, data)
    if not auth:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    return {"access_token": auth["token"], "token_type": "bearer"}
