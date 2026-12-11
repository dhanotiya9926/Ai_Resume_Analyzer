
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import resume, job, matching, auth

from app.database import Base, engine

# Import all models
from app.models.user import User
from app.models.resume import Resume
from app.models.job import Job
from app.models.analysis import Analysis


app = FastAPI(
    title="AI Resume Analyzer & Job Matcher",
    description="AI-powered Resume Analysis, Job Matching and Role-Based Authentication System",
    version="1.1.0"
)


# =========================
# Create Database Tables
# =========================

Base.metadata.create_all(bind=engine)


# =========================
# CORS Configuration
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",

        # Add your deployed Vercel frontend URL here
        "https://ai-resume-analyzer-seven-lake.vercel.app/"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# Home Route
# =========================

@app.get("/")
def home():

    return {
        "message": "Welcome to AI Resume Analyzer & Job Matcher",
        "status": "Application is running"
    }


# =========================
# About Route
# =========================

@app.get("/about")
def about():

    return {
        "project": "AI Resume Analyzer & Job Matcher",
        "purpose": "Resume Analysis, Job Matching and Role-Based Authentication"
    }


# =========================
# Register Application Routers
# =========================

app.include_router(auth.router)
app.include_router(resume.router)
app.include_router(job.router)
app.include_router(matching.router)

app = FastAPI(
    title="AI Resume Analyzer & Job Matcher",
    description="AI-powered Resume Analysis, Job Matching and Role-Based Authentication System",
    version="1.1.0"
)


# =========================
# CORS Configuration
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# Home Route
# =========================

@app.get("/")
def home():

    return {
        "message": "Welcome to AI Resume Analyzer & Job Matcher",
        "status": "Application is running"
    }


# =========================
# About Route
# =========================

@app.get("/about")
def about():

    return {
        "project": "AI Resume Analyzer & Job Matcher",
        "purpose": "Resume Analysis, Job Matching and Role-Based Authentication"
    }


# =========================
# Register Application Routers
# =========================

app.include_router(auth.router)
app.include_router(resume.router)
app.include_router(job.router)
app.include_router(matching.router)
