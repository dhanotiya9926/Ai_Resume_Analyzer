from pydantic import BaseModel
from datetime import datetime


class ResumeResponse(BaseModel):
    id: int
    user_id: int
    filename: str
    extracted_text: str | None
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}