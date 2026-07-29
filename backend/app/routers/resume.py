from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.utils.dependencies import get_current_user

from app.models.user import User

from app.schemas.resume import ResumeResponse

from app.services.resume_service import upload_resume

router = APIRouter(
    prefix="/resume",
    tags=["Resume"]
)


@router.post(
    "/upload",
    response_model=ResumeResponse
)
def upload(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return upload_resume(
        current_user,
        file,
        db
    )