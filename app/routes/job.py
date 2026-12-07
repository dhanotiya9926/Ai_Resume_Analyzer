from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.job import Job
from app.models.user import User
from app.schemas.job import JobDescription
from app.services.auth_service import get_current_user

router = APIRouter(prefix="/job", tags=["Job"])


# Create a new job
@router.post("/create", status_code=status.HTTP_201_CREATED)
def create_job(
    job_data: JobDescription,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    title = job_data.title.strip()
    description = job_data.description.strip()
    company = job_data.company.strip() if job_data.company else None

    if not title:
        raise HTTPException(
            status_code=400,
            detail="Job title cannot be empty"
        )

    if not description:
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty"
        )

    new_job = Job(
        user_id=current_user.id,
        title=title,
        company=company,
        description=description
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return {
        "message": "Job created successfully",
        "job_id": new_job.id,
        "title": new_job.title,
        "company": new_job.company,
        "description": new_job.description
    }


# Get all available jobs
@router.get("/available")
def get_available_jobs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    jobs = (
        db.query(Job)
        .order_by(Job.created_at.desc())
        .all()
    )

    return jobs


# Get jobs created by logged-in user
@router.get("/user/my-jobs")
def get_my_jobs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    jobs = (
        db.query(Job)
        .filter(Job.user_id == current_user.id)
        .order_by(Job.created_at.desc())
        .all()
    )

    return jobs


# Get a specific job created by logged-in user
@router.get("/{job_id}")
def get_job(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = (
        db.query(Job)
        .filter(
            Job.id == job_id,
            Job.user_id == current_user.id
        )
        .first()
    )

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return job


# Delete a job created by logged-in user
@router.delete("/{job_id}")
def delete_job(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = (
        db.query(Job)
        .filter(
            Job.id == job_id,
            Job.user_id == current_user.id
        )
        .first()
    )

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    db.delete(job)
    db.commit()

    return {
        "message": "Job deleted successfully"
    }