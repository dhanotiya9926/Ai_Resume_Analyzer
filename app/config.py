
import os
from dotenv import load_dotenv

load_dotenv()


# =========================
# Database Configuration
# =========================

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing in .env file")


# =========================
# Gemini AI Configuration
# =========================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# =========================
# JWT Authentication
# =========================

SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
    raise ValueError("SECRET_KEY is missing in .env file")

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30


