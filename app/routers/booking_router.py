from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas, crud, auth

router = APIRouter(prefix="/bookings", tags=["การจอง"])


def get_current_user_payload(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="กรุณาใส่ token")

    try:
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise HTTPException(status_code=401, detail="รูปแบบ token ไม่ถูกต้อง")
    except ValueError:
        raise HTTPException(status_code=401, detail="รูปแบบ Authorization ไม่ถูกต้อง")

    payload = auth.decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="token ไม่ถูกต้องหรือหมดอายุ")

    return payload


@router.post("/", summary="จองรถ", description="ใช้สำหรับสร้างรายการจองรถ")
def create_booking(
    booking: schemas.BookingCreate,
    db: Session = Depends(get_db),
    payload: dict = Depends(get_current_user_payload)
):
    user_id = payload.get("user_id")
    db_booking, error = crud.create_booking(db, user_id, booking)

    if error:
        raise HTTPException(status_code=400, detail=error)

    return {
        "message": "จองรถสำเร็จ",
        "booking": db_booking
    }


@router.get("/me", summary="ดูการจองของฉัน", description="แสดงรายการจองของผู้ใช้ที่เข้าสู่ระบบ")
def my_bookings(
    db: Session = Depends(get_db),
    payload: dict = Depends(get_current_user_payload)
):
    user_id = payload.get("user_id")
    return crud.get_bookings_by_user(db, user_id)


@router.get("/", summary="ดูการจองทั้งหมด", description="สำหรับผู้ดูแลระบบดูรายการจองทั้งหมด")
def all_bookings(
    db: Session = Depends(get_db),
    payload: dict = Depends(get_current_user_payload)
):
    if payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="เฉพาะผู้ดูแลระบบเท่านั้น")

    return crud.get_all_bookings(db)


@router.put("/{booking_id}/status", summary="เปลี่ยนสถานะการจอง", description="สำหรับผู้ดูแลระบบอัปเดตสถานะการจอง")
def update_booking_status(
    booking_id: int,
    status: str,
    db: Session = Depends(get_db),
    payload: dict = Depends(get_current_user_payload)
):
    if payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="เฉพาะผู้ดูแลระบบเท่านั้น")

    updated = crud.update_booking_status(db, booking_id, status)
    if not updated:
        raise HTTPException(status_code=404, detail="ไม่พบรายการจอง")

    return {"message": "อัปเดตสถานะการจองสำเร็จ", "booking": updated}