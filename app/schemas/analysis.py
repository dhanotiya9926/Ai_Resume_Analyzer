
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class AnalysisResponse(BaseModel):
    id: int
    resume_id: int
    job_id: int
    matching_percentage: float
    matched_skills: list[str]
    missing_skills: list[str]
    ats_score: float | None
    ai_suggestions: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
