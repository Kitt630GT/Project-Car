from datetime import date
from typing import Optional
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class CarCreate(BaseModel):
    brand: str
    model: str
    plate_number: str
    color: str
    price_per_day: float
    image_url: Optional[str] = None


class BookingCreate(BaseModel):
    car_id: int
    start_date: date
    end_date: date