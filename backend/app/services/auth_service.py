from datetime import datetime, timedelta

from datetime import datetime

from app.utils.security import verify_otp
from app.utils.security import verify_password, create_access_token

from sqlalchemy.orm import Session

from app.models.user import User
from app.models.otp import OTP
from app.schemas.user import UserRegister
from app.utils.security import hash_password, hash_otp
from app.utils.otp import generate_otp
from app.utils.email import send_otp_email


def register_user(user: UserRegister, db: Session):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        return None

    # Create user
    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password_hash=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Generate OTP
    otp = generate_otp()

    # Save OTP
    otp_record = OTP(
        user_id=new_user.id,
        otp_code=hash_otp(otp),
        expires_at=datetime.utcnow() + timedelta(minutes=5),
        is_used=False
    )

    db.add(otp_record)
    db.commit()
    db.refresh(otp_record)

    print("OTP saved with ID:", otp_record.id)

    # Send Email
    send_otp_email(new_user.email, otp)

    return new_user




def verify_user_otp(email: str, otp: str, db: Session):

    user = db.query(User).filter(User.email == email).first()

    if not user:
        return "USER_NOT_FOUND"

    otp_record = (
        db.query(OTP)
        .filter(
            OTP.user_id == user.id,
            OTP.is_used == False
        )
        .order_by(OTP.created_at.desc())
        .first()
    )

    if not otp_record:
        return "OTP_NOT_FOUND"

    if otp_record.expires_at < datetime.utcnow():
        return "OTP_EXPIRED"

    if not verify_otp(otp, otp_record.otp_code):
        return "INVALID_OTP"

    otp_record.is_used = True
    user.is_verified = True

    db.commit()

    return "SUCCESS"

def login_user(email: str, password: str, db: Session):

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if not existing_user:
        return None

    if not existing_user.is_verified:
        return "not_verified"

    if not verify_password(password, existing_user.password_hash):
        return "wrong_password"

    token = create_access_token(
        data={"sub": existing_user.email}
    )

    return token