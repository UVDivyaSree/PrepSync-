from sqlalchemy.orm import Session

from app.models.job_description import JobDescription
from app.models.user import User
from app.schemas.job_description import JobDescriptionCreate


def create_job_description(
    current_user: User,
    data: JobDescriptionCreate,
    db: Session
):

    clean_text = (
        data.job_description
        .replace("\r\n", "\n")
        .replace("\r", "\n")
        .strip()
    )

    jd = JobDescription(
        user_id=current_user.id,
        company=data.company,
        job_title=data.job_title,
        job_description=clean_text
    )

    db.add(jd)
    db.commit()
    db.refresh(jd)

    return jd