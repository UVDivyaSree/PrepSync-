from datetime import datetime
from pydantic import BaseModel, ConfigDict


class AnalysisHistoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    company: str
    job_title: str
    resume_name: str

    ats_score: int
    match_percentage: int

    overall_result: str
    review_status: str

    created_at: datetime