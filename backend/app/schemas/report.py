
from datetime import datetime
from pydantic import BaseModel


class ReportResponse(BaseModel):
    id: int

    company: str
    job_title: str
    resume_name: str

    ats_score: int
    match_percentage: int
    overall_result: str

    analysis_json: dict

    created_at: datetime

    class Config:
        from_attributes = True