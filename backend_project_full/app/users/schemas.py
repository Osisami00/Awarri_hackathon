
from pydantic import BaseModel

class UserCreate(BaseModel):
    full_name: str
    phone: str
    password: str
    email: str | None = None

class UserLogin(BaseModel):
    phone: str
    password: str

class UserOut(BaseModel):
    id: int
    full_name: str
    phone: str
    email: str | None = None

    class Config:
        orm_mode = True
