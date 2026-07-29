from sqlalchemy.orm import Session

from app.models.analysis import Analysis
from app.models.user import User
from app.models.resume import Resume
from app.models.job_description import JobDescription


def save_analysis(
    current_user: User,
    resume: Resume,
    job_description: JobDescription,
    result: dict,
    db: Session
):

    analysis = Analysis(
        user_id=current_user.id,
        resume_id=resume.id,
        job_description_id=job_description.id,
        ats_score=result["ats_score"],
        match_percentage=result["match_percentage"],
        overall_result=result["overall_result"],
        analysis_json=result
    )

    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    return analysis


def get_analysis_history(
    current_user: User,
    db: Session
):

    analyses = (
        db.query(Analysis)
        .filter(
            Analysis.user_id == current_user.id
        )
        .order_by(
            Analysis.created_at.desc()
        )
        .all()
    )

    history = []

    for analysis in analyses:

        suggestions = analysis.analysis_json.get(
            "resume_suggestions",
            []
        )

        review_status = "Resume Ready"

        for suggestion in suggestions:

            text = suggestion.lower()

            if "project" in text:
                review_status = "Add More Projects"
                break

            elif "keyword" in text:
                review_status = "Improve ATS Keywords"
                break

            elif "skill" in text:
                review_status = "Add Missing Skills"
                break

            elif "certification" in text:
                review_status = "Update Certifications"
                break

            elif "experience" in text:
                review_status = "Improve Experience Section"
                break

            elif "quantify" in text:
                review_status = "Add Measurable Achievements"
                break

            elif "summary" in text:
                review_status = "Improve Professional Summary"
                break

        history.append(
            {
                "id": analysis.id,
                "company": analysis.job_description.company,
                "job_title": analysis.job_description.job_title,
                "resume_name": analysis.resume.file_name,
                "ats_score": analysis.ats_score,
                "match_percentage": analysis.match_percentage,
                "overall_result": analysis.overall_result,
                "review_status": review_status,
                "created_at": analysis.created_at,
            }
        )

    return history

def get_analysis_report(
    analysis_id: int,
    current_user: User,
    db: Session
):
    analysis = (
        db.query(Analysis)
        .filter(
            Analysis.id == analysis_id,
            Analysis.user_id == current_user.id
        )
        .first()
    )

    if not analysis:
        return None

    return {
        "id": analysis.id,
        "company": analysis.job_description.company,
        "job_title": analysis.job_description.job_title,
        "resume_name": analysis.resume.file_name,
        "ats_score": analysis.ats_score,
        "match_percentage": analysis.match_percentage,
        "overall_result": analysis.overall_result,
        "analysis_json": analysis.analysis_json,
        "created_at": analysis.created_at
    }

def delete_analysis_report(
    analysis_id: int,
    current_user: User,
    db: Session
):

    analysis = (
        db.query(Analysis)
        .filter(
            Analysis.id == analysis_id,
            Analysis.user_id == current_user.id
        )
        .first()
    )

    if not analysis:
        return False

    db.delete(analysis)
    db.commit()

    return True