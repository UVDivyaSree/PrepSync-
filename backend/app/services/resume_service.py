import os
import shutil

from fastapi import UploadFile, HTTPException
from sqlalchemy.orm import Session

from app.models.resume import Resume
from app.models.user import User
from app.utils.resume_parser import extract_text_from_pdf

UPLOAD_FOLDER = "uploads/resumes"


def upload_resume(
    current_user: User,
    file: UploadFile,
    db: Session
):

    # Allow only PDF and DOCX
    allowed_extensions = [".pdf", ".docx"]

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed."
        )

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    filename = f"{current_user.id}_{file.filename}"

    file_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract resume text
    resume_text = extract_text_from_pdf(file_path)

    # Check if user already has a resume
    existing_resume = db.query(Resume).filter(
        Resume.user_id == current_user.id
    ).first()

    if existing_resume:

        # Delete old resume file
        if os.path.exists(existing_resume.file_path):
            os.remove(existing_resume.file_path)

        # Update resume details
        existing_resume.file_name = filename
        existing_resume.file_path = file_path
        existing_resume.resume_text = resume_text

        db.commit()
        db.refresh(existing_resume)

        return existing_resume

    # Create new resume record
    resume = Resume(
        user_id=current_user.id,
        file_name=filename,
        file_path=file_path,
        resume_text=resume_text
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    return resume