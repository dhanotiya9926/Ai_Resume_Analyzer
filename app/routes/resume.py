
import os
import shutil
import uuid

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File
)

from sqlalchemy.orm import Session
from pypdf import PdfReader

from app.database import get_db
from app.models.resume import Resume
from app.models.user import User
from app.services.auth_service import get_current_user


router = APIRouter(prefix="/resume", tags=["Resume"])

UPLOAD_DIR = "uploads"
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB

os.makedirs(UPLOAD_DIR, exist_ok=True)


# Upload Resume
@router.post("/upload")
def upload_resume(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Validate File Extension
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # Validate Content Type
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Invalid file content type"
        )

    # Read File and Validate Size
    file_content = file.file.read()

    if len(file_content) == 0:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File size must be less than or equal to 5 MB"
        )

    # Generate Unique Filename
    unique_filename = f"{current_user.id}_{uuid.uuid4().hex}.pdf"

    file_path = os.path.join(
        UPLOAD_DIR,
        unique_filename
    )

    # Save File
    try:
        with open(file_path, "wb") as buffer:
            buffer.write(file_content)

        # Extract PDF Text
        reader = PdfReader(file_path)

        if reader.is_encrypted:
            raise HTTPException(
                status_code=400,
                detail="Encrypted PDF files are not supported"
            )

        resume_text = ""

        for page in reader.pages:
            text = page.extract_text()

            if text:
                resume_text += text + "\n"

        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from PDF. Please upload a text-based PDF."
            )

    except HTTPException:
        if os.path.exists(file_path):
            os.remove(file_path)
        raise

    except Exception:
        if os.path.exists(file_path):
            os.remove(file_path)

        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted PDF file"
        )

    # Save Resume in Database
    try:
        new_resume = Resume(
            user_id=current_user.id,
            filename=file.filename,
            file_path=file_path,
            extracted_text=resume_text,
            status="uploaded"
        )

        db.add(new_resume)
        db.commit()
        db.refresh(new_resume)

    except Exception:
        db.rollback()

        if os.path.exists(file_path):
            os.remove(file_path)

        raise HTTPException(
            status_code=500,
            detail="Failed to save resume in database"
        )

    return {
        "message": "Resume uploaded successfully",
        "resume_id": new_resume.id,
        "filename": new_resume.filename,
        "file_size": len(file_content),
        "status": new_resume.status
    }


# Get Resume By ID
@router.get("/{resume_id}")
def get_resume(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    resume = db.query(Resume).filter(
        Resume.id == resume_id,
        Resume.user_id == current_user.id
    ).first()

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    return resume


# Get My Resumes
@router.get("/user/my-resumes")
def get_my_resumes(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    resumes = db.query(Resume).filter(
        Resume.user_id == current_user.id
    ).all()

    return resumes


# Delete Resume
@router.delete("/{resume_id}")
def delete_resume(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    resume = db.query(Resume).filter(
        Resume.id == resume_id,
        Resume.user_id == current_user.id
    ).first()

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    if os.path.exists(resume.file_path):
        os.remove(resume.file_path)

    db.delete(resume)
    db.commit()

    return {
        "message": "Resume deleted successfully"
    }


# Basic Resume Analysis
@router.post("/analyze/{resume_id}")
def analyze_resume(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    resume = db.query(Resume).filter(
        Resume.id == resume_id,
        Resume.user_id == current_user.id
    ).first()

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    from app.services.resume_service import analyze_resume as analyze_resume_text

    result = analyze_resume_text(
        resume.extracted_text or ""
    )

    return {
        "resume_id": resume.id,
        "filename": resume.filename,
        "analysis": result
    }
