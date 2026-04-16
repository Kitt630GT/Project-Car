from datetime import timedelta
from sqlalchemy.orm import Session
from . import models, schemas, auth


# ---------------- USER ----------------
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def create_user(db: Session, user: schemas.UserCreate, role: str = "user"):
    hashed_password = auth.hash_password(user.password)
    db_user = models.User(
        full_name=user.full_name,
        email=user.email,
        password_hash=hashed_password,
        role=role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_all_users(db: Session):
    return db.query(models.User).all()


# ---------------- CAR ----------------
def create_car(db: Session, car: schemas.CarCreate):
    db_car = models.Car(**car.dict())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car


def get_all_cars(db: Session):
    return db.query(models.Car).all()


def get_car_by_id(db: Session, car_id: int):
    return db.query(models.Car).filter(models.Car.id == car_id).first()


def update_car(db: Session, car_id: int, car_data: schemas.CarCreate):
    car = get_car_by_id(db, car_id)
    if not car:
        return None

    car.brand = car_data.brand
    car.model = car_data.model
    car.plate_number = car_data.plate_number
    car.color = car_data.color
    car.price_per_day = car_data.price_per_day
    car.image_url = car_data.image_url

    db.commit()
    db.refresh(car)
    return car


def delete_car(db: Session, car_id: int):
    car = get_car_by_id(db, car_id)
    if not car:
        return None

    db.delete(car)
    db.commit()
    return car


# ---------------- BOOKING ----------------
def create_booking(db: Session, user_id: int, booking: schemas.BookingCreate):
    car = get_car_by_id(db, booking.car_id)
    if not car:
        return None, "ไม่พบรถ"

    if booking.end_date < booking.start_date:
        return None, "วันคืนรถต้องมากกว่าหรือเท่ากับวันรับรถ"

    existing_booking = db.query(models.Booking).filter(
        models.Booking.car_id == booking.car_id,
        models.Booking.booking_status != "cancelled",
        models.Booking.start_date <= booking.end_date,
        models.Booking.end_date >= booking.start_date
    ).first()

    if existing_booking:
        return None, "รถคันนี้ถูกจองในช่วงวันที่เลือกแล้ว"

    total_days = (booking.end_date - booking.start_date).days + 1
    total_price = total_days * car.price_per_day

    db_booking = models.Booking(
        user_id=user_id,
        car_id=booking.car_id,
        start_date=booking.start_date,
        end_date=booking.end_date,
        total_days=total_days,
        total_price=total_price,
        booking_status="pending"
    )

    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking, None


def get_bookings_by_user(db: Session, user_id: int):
    return db.query(models.Booking).filter(models.Booking.user_id == user_id).all()


def get_all_bookings(db: Session):
    return db.query(models.Booking).all()


def update_booking_status(db: Session, booking_id: int, status: str):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        return None

    booking.booking_status = status
    db.commit()
    db.refresh(booking)
    return booking