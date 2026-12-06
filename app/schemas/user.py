
from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Literal


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

    role: Literal["job_seeker", "recruiter"] = "job_seeker"


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: Literal["job_seeker", "recruiter"]

    model_config = ConfigDict(from_attributes=True)


class UserUpdate(BaseModel):
    name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)
