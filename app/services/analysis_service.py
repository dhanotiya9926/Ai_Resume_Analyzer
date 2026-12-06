
from sqlalchemy.orm import Session

from app.models.analysis import Analysis


def save_analysis(
    db: Session,
    resume_id: int,
    job_id: int,
    matching_percentage: float,
    matched_skills: list[str],
    missing_skills: list[str],
    ats_score: float | None = None,
    ai_suggestions: str | None = None
):
    new_analysis = Analysis(
        resume_id=resume_id,
        job_id=job_id,
        matching_percentage=matching_percentage,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        ats_score=ats_score,
        ai_suggestions=ai_suggestions
    )

    db.add(new_analysis)
    db.commit()
    db.refresh(new_analysis)

    return new_analysis
