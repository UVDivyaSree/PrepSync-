from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.utils.dependencies import get_current_user

from app.models.user import User
from app.models.resume import Resume
from app.models.job_description import JobDescription

from app.schemas.analysis import AnalysisResponse

from app.services.ai_service import analyze_resume


from typing import List

from app.schemas.report import ReportResponse


from app.schemas.analysis_history import AnalysisHistoryResponse
from app.services.analysis_service import (
    save_analysis,
    get_analysis_history,
    get_analysis_report,
    delete_analysis_report
)


router = APIRouter(
    prefix="/ai",
    tags=["AI Analysis"]
)


@router.post(
    "/analyze",
    response_model=AnalysisResponse
)
def analyze(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    resume = (
        db.query(Resume)
        .filter(Resume.user_id == current_user.id)
        .first()
    )

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    job_description = (
        db.query(JobDescription)
        .filter(JobDescription.user_id == current_user.id)
        .order_by(JobDescription.created_at.desc())
        .first()
    )

    if not job_description:
        raise HTTPException(
            status_code=404,
            detail="Job Description not found."
        )

    result = analyze_resume(
      resume.resume_text,
      job_description.job_description
    )

    save_analysis(
    current_user=current_user,
    resume=resume,
    job_description=job_description,
    result=result,
    db=db
  )

    return result

@router.get(
    "/history",
    response_model=List[AnalysisHistoryResponse]
)
def analysis_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return get_analysis_history(
        current_user,
        db
    )

@router.get(
    "/history/{analysis_id}",
    response_model=ReportResponse
)
def view_report(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    report = get_analysis_report(
        analysis_id,
        current_user,
        db
    )

    if not report:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    return report


@router.delete("/history/{analysis_id}")
def delete_report(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    deleted = delete_analysis_report(
        analysis_id,
        current_user,
        db
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    return {
        "message": "Report deleted successfully."
    }