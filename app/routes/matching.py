
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.resume import Resume
from app.models.job import Job
from app.models.analysis import Analysis
from app.models.user import User

from app.services.auth_service import get_current_user
from app.services.matching_service import match_resume_with_job
from app.services.ai_service import analyze_resume_with_ai
from app.services.analysis_service import save_analysis
from app.schemas.analysis import AnalysisResponse
from pydantic import BaseModel, Field

router = APIRouter(prefix="/matching", tags=["Matching"])
class CustomJobAnalysisRequest(BaseModel):
    resume_id: int
    job_title: str = Field(min_length=2, max_length=150)
    company: str | None = None
    job_description: str = Field(min_length=50, max_length=10000)

# Analyze Resume With Any Available Job
@router.post("/analyze")
def analyze_resume_job(
    resume_id: int,
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Check Resume Ownership
    resume = db.query(Resume).filter(
        Resume.id == resume_id,
        Resume.user_id == current_user.id
    ).first()

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    # Check Job Exists
    # User can analyze resume against any recruiter's job
    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    # Skill Matching
    matching_result = match_resume_with_job(
        resume.extracted_text or "",
        job.description
    )

    # Gemini AI Analysis
    ai_result = analyze_resume_with_ai(
        resume.extracted_text or "",
        job.description
    )

    # Save Analysis In Database
    saved_analysis = save_analysis(
        db=db,
        resume_id=resume.id,
        job_id=job.id,
        matching_percentage=matching_result["matching_percentage"],
        matched_skills=matching_result["matched_skills"],
        missing_skills=matching_result["missing_skills"],
        ats_score=ai_result["ats_score"],
        ai_suggestions=str(ai_result)
    )

    return {
        "message": "Resume analysis completed successfully",
        "analysis_id": saved_analysis.id,
        "resume_id": resume.id,
        "job_id": job.id,
        "matching_percentage": matching_result["matching_percentage"],
        "matched_skills": matching_result["matched_skills"],
        "missing_skills": matching_result["missing_skills"],
        "ats_score": ai_result["ats_score"],
        "strengths": ai_result["strengths"],
        "weaknesses": ai_result["weaknesses"],
        "ai_missing_skills": ai_result["missing_skills"],
        "suggestions": ai_result["suggestions"],
        "overall_feedback": ai_result["overall_feedback"]
    }


# Get Analysis Result
@router.get("/result/{analysis_id}")
def get_analysis_result(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    analysis = db.query(Analysis).join(
        Resume,
        Analysis.resume_id == Resume.id
    ).filter(
        Analysis.id == analysis_id,
        Resume.user_id == current_user.id
    ).first()

    if analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found"
        )

    return {
        "analysis_id": analysis.id,
        "resume_id": analysis.resume_id,
        "job_id": analysis.job_id,
        "matching_percentage": analysis.matching_percentage,
        "matched_skills": analysis.matched_skills,
        "missing_skills": analysis.missing_skills,
        "ats_score": analysis.ats_score,
        "ai_suggestions": analysis.ai_suggestions,
        "created_at": analysis.created_at
    }


# Get User Analysis History
@router.get("/history", response_model=list[AnalysisResponse])
def get_analysis_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    analyses = db.query(Analysis).join(
        Resume,
        Analysis.resume_id == Resume.id
    ).filter(
        Resume.user_id == current_user.id
    ).order_by(
        Analysis.created_at.desc()
    ).all()

    return analyses
# Analyze Resume Against Custom Job Description
@router.post("/analyze-custom")
def analyze_custom_job(
    request: CustomJobAnalysisRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Check Resume Ownership
    resume = db.query(Resume).filter(
        Resume.id == request.resume_id,
        Resume.user_id == current_user.id
    ).first()

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    resume_text = resume.extracted_text or ""
    job_description = request.job_description

    # Skill Matching
    matching_result = match_resume_with_job(
        resume_text,
        job_description
    )

    # Gemini AI Analysis
    ai_result = analyze_resume_with_ai(
        resume_text,
        job_description
    )

    return {
        "message": "Custom job analysis completed successfully",
        "job_title": request.job_title,
        "company": request.company,
        "matching_percentage": matching_result["matching_percentage"],
        "matched_skills": matching_result["matched_skills"],
        "missing_skills": matching_result["missing_skills"],
        "ats_score": ai_result["ats_score"],
        "strengths": ai_result["strengths"],
        "weaknesses": ai_result["weaknesses"],
        "ai_missing_skills": ai_result["missing_skills"],
        "suggestions": ai_result["suggestions"],
        "overall_feedback": ai_result["overall_feedback"]
    }
