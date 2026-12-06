
from app.database import Base, engine

from app.models import User, Resume, Job, Analysis


# =========================
# Create Database Tables
# =========================

Base.metadata.create_all(bind=engine)


print("Database tables created successfully!")
