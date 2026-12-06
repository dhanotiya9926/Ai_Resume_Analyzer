
from pydantic import BaseModel, Field


class JobDescription(BaseModel):
    title: str = Field(
        min_length=2,
        max_length=150
    )

    company: str | None = Field(
        default=None,
        max_length=150
    )

    description: str = Field(
        min_length=50,
        max_length=10000
    )
