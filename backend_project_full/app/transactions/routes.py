
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.auth import get_current_user
from app.db.database import get_db

router = APIRouter()

@router.get("/history")
def history(current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = db.query(models.Transaction).filter(models.Transaction.user_id == current_user.id).all()
    return {"history": rows}
