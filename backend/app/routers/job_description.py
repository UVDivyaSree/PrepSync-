from fastapi import APIRouter, Depends, Form
from sqlalchemy.orm import Session

from app.database import get_db
from app.utils.dependencies import get_current_user

from app.models.user import User

from app.schemas.job_description import (
    JobDescriptionCreate,
    JobDescriptionResponse
)

from app.services.job_description_service import create_job_description

router = APIRouter(
    prefix="/jd",
    tags=["Job Description"]
)


@router.post(
    "/",
    response_model=JobDescriptionResponse
)
def create_jd(
    company: str = Form(...),
    job_title: str = Form(...),
    job_description: str = Form(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    data = JobDescriptionCreate(
        company=company,
        job_title=job_title,
        job_description=job_description
    )

    return create_job_description(
        current_user,
        data,
        db
    )