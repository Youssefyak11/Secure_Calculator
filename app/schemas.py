from pydantic import BaseModel, EmailStr, constr
from typing import Optional
from datetime import datetime


# ---------- USER SCHEMAS ----------

class UserBase(BaseModel):
    username: constr(min_length=3, max_length=50)
    email: EmailStr


class UserCreate(UserBase):
    password: constr(min_length=8)


class UserLogin(BaseModel):
    username: str
    password: str


class UserRead(UserBase):
    id: int

    class Config:
        orm_mode = True


# ---------- CALCULATION SCHEMAS ----------

class CalculationBase(BaseModel):
    expression: str
    result: float


class CalculationCreate(CalculationBase):
    user_id: Optional[int] = None


class CalculationRead(CalculationBase):
    id: int
    created_at: datetime
    user_id: Optional[int] = None

    class Config:
        orm_mode = True
