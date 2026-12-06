from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    Float,
    JSON,
    Text,
    DateTime,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Analysis(Base):

    __tablename__ = "analyses"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    resume_id: Mapped[int] = mapped_column(
        ForeignKey("resumes.id", ondelete="CASCADE"),
        nullable=False
    )

    job_id: Mapped[int] = mapped_column(
        ForeignKey("jobs.id", ondelete="CASCADE"),
        nullable=False
    )

    matching_percentage: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    matched_skills: Mapped[list] = mapped_column(
        JSON,
        nullable=False
    )

    missing_skills: Mapped[list] = mapped_column(
        JSON,
        nullable=False
    )

    ats_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    ai_suggestions: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    resume = relationship(
        "Resume",
        back_populates="analyses"
    )

    job = relationship(
        "Job",
        back_populates="analyses"
    )