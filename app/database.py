
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.config import DATABASE_URL


# =========================
# Database Engine
# =========================

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)


# =========================
# Database Session
# =========================

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# =========================
# SQLAlchemy Base Class
# =========================

class Base(DeclarativeBase):
    pass


# =========================
# Database Dependency
# =========================

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
