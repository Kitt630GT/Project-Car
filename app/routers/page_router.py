from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session
from fastapi.templating import Jinja2Templates
from ..database import get_db
from .. import crud

router = APIRouter(tags=["หน้าเว็บ"])

templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"request": request}
    )


@router.get("/login-page")
def login_page(request: Request):
    return templates.TemplateResponse(
        request,
        "login.html",
        {"request": request}
    )


@router.get("/register-page")
def register_page(request: Request):
    return templates.TemplateResponse(
        request,
        "register.html",
        {"request": request}
    )


@router.get("/cars-page")
def cars_page(request: Request, db: Session = Depends(get_db)):
    cars = crud.get_all_cars(db)
    return templates.TemplateResponse(
        request,
        "cars.html",
        {"request": request, "cars": cars}
    )


@router.get("/cars-page/{car_id}")
def car_detail_page(car_id: int, request: Request, db: Session = Depends(get_db)):
    car = crud.get_car_by_id(db, car_id)
    return templates.TemplateResponse(
        request,
        "car_detail.html",
        {"request": request, "car": car}
    )


@router.get("/bookings-page")
def bookings_page(request: Request):
    return templates.TemplateResponse(
        request,
        "bookings.html",
        {"request": request}
    )


@router.get("/admin")
def admin_dashboard(request: Request, db: Session = Depends(get_db)):
    cars = crud.get_all_cars(db)
    bookings = crud.get_all_bookings(db)
    return templates.TemplateResponse(
        request,
        "admin_dashboard.html",
        {"request": request, "cars": cars, "bookings": bookings}
    )


@router.get("/admin/cars")
def admin_cars(request: Request, db: Session = Depends(get_db)):
    cars = crud.get_all_cars(db)
    return templates.TemplateResponse(
        request,
        "admin_cars.html",
        {"request": request, "cars": cars}
    )


@router.get("/admin/bookings")
def admin_bookings(request: Request, db: Session = Depends(get_db)):
    bookings = crud.get_all_bookings(db)
    return templates.TemplateResponse(
        request,
        "admin_bookings.html",
        {"request": request, "bookings": bookings}
    )