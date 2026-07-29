from datetime import datetime

from pydantic import BaseModel


class JobDescriptionCreate(BaseModel):
    company: str
    job_title: str
    job_description: str


class JobDescriptionResponse(BaseModel):
    id: int
    company: str
    job_title: str
    job_description: str
    created_at: datetime

    class Config:
        from_attributes = True