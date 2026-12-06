
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import resume, job, matching, auth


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
