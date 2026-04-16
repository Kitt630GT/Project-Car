from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .database import Base, engine
from .routers import auth_router, car_router, booking_router, page_router

app = FastAPI(
    title="CarHUB - ระบบเช่ารถออนไลน์",
    description="ระบบสำหรับสมัครสมาชิก ดูรถเช่า จองรถ และจัดการข้อมูลรถผ่านผู้ดูแลระบบ",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(auth_router.router)
app.include_router(car_router.router)
app.include_router(booking_router.router)
app.include_router(page_router.router)