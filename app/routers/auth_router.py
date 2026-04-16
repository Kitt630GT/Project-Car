from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas, crud, auth

router = APIRouter(tags=["การยืนยันตัวตน"])


@router.post("/register", summary="สมัครสมาชิก", description="ใช้สำหรับสมัครสมาชิกผู้ใช้งานใหม่")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = crud.get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="อีเมลนี้ถูกใช้งานแล้ว")

    new_user = crud.create_user(db, user)

    return {
        "message": "สมัครสมาชิกสำเร็จ",
        "user": {
            "id": new_user.id,
            "full_name": new_user.full_name,
            "email": new_user.email,
            "role": new_user.role
        }
    }


@router.post("/login", summary="เข้าสู่ระบบ", description="ใช้สำหรับเข้าสู่ระบบและรับ JWT Token")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, user.email)

    if not db_user or not auth.verify_password(user.password, db_user.password_hash):
        raise HTTPException(status_code=401, detail="อีเมลหรือรหัสผ่านไม่ถูกต้อง")

    access_token = auth.create_access_token(
        data={"sub": db_user.email, "role": db_user.role, "user_id": db_user.id}
    )

    return {
        "message": "เข้าสู่ระบบสำเร็จ",
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": db_user.id,
            "full_name": db_user.full_name,
            "email": db_user.email,
            "role": db_user.role
        }
    }