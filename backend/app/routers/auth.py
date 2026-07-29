from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm


from app.database import get_db

from app.schemas.user import (
    UserRegister,
    UserResponse,
    UserLogin
)

from app.schemas.otp import VerifyOTP

from app.services.auth_service import (
    register_user,
    verify_user_otp,
    login_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserResponse)
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):
    new_user = register_user(user, db)

    if new_user is None:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    return new_user


@router.post("/verify-otp")
def verify_otp(
    data: VerifyOTP,
    db: Session = Depends(get_db)
):
    result = verify_user_otp(
        data.email,
        data.otp,
        db
    )

    if result == "USER_NOT_FOUND":
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if result == "OTP_NOT_FOUND":
        raise HTTPException(
            status_code=404,
            detail="OTP not found"
        )

    if result == "OTP_EXPIRED":
        raise HTTPException(
            status_code=400,
            detail="OTP expired"
        )

    if result == "INVALID_OTP":
        raise HTTPException(
            status_code=400,
            detail="Invalid OTP"
        )

    return {
        "message": "Email verified successfully!"
    }




@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    token = login_user(
        form_data.username,
        form_data.password,
        db
    )

    if token is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if token == "not_verified":
        raise HTTPException(
            status_code=400,
            detail="Please verify your email first"
        )

    if token == "wrong_password":
        raise HTTPException(
            status_code=400,
            detail="Incorrect password"
        )

    return {
        "access_token": token,
        "token_type": "bearer"
    }