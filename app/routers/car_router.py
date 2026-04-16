from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas, crud

router = APIRouter(prefix="/cars", tags=["รถเช่า"])


@router.post("/", summary="เพิ่มรถ", description="เพิ่มข้อมูลรถเข้าสู่ระบบ")
def create_car(car: schemas.CarCreate, db: Session = Depends(get_db)):
    new_car = crud.create_car(db, car)
    return {"message": "เพิ่มรถสำเร็จ", "car": new_car}


@router.get("/", summary="ดูรายการรถทั้งหมด", description="แสดงรายการรถทั้งหมดในระบบ")
def get_cars(db: Session = Depends(get_db)):
    return crud.get_all_cars(db)


@router.get("/{car_id}", summary="ดูรายละเอียดรถ", description="แสดงข้อมูลรถตามรหัสรถ")
def get_car(car_id: int, db: Session = Depends(get_db)):
    car = crud.get_car_by_id(db, car_id)
    if not car:
        raise HTTPException(status_code=404, detail="ไม่พบรถ")
    return car


@router.put("/{car_id}", summary="แก้ไขข้อมูลรถ", description="แก้ไขข้อมูลรถในระบบ")
def update_car(car_id: int, car: schemas.CarCreate, db: Session = Depends(get_db)):
    updated_car = crud.update_car(db, car_id, car)
    if not updated_car:
        raise HTTPException(status_code=404, detail="ไม่พบรถ")
    return {"message": "แก้ไขข้อมูลรถสำเร็จ", "car": updated_car}


@router.delete("/{car_id}", summary="ลบรถ", description="ลบข้อมูลรถออกจากระบบ")
def delete_car(car_id: int, db: Session = Depends(get_db)):
    deleted_car = crud.delete_car(db, car_id)
    if not deleted_car:
        raise HTTPException(status_code=404, detail="ไม่พบรถ")
    return {"message": "ลบรถสำเร็จ"}