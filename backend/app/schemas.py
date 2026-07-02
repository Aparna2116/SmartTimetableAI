from pydantic import BaseModel, EmailStr
from typing import Optional

class TeacherCreate(BaseModel):
    name: str
    email: EmailStr
    designation: Optional[str] = None
    max_periods_per_day: int = 5

class TeacherResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    designation: Optional[str]
    max_periods_per_day: int

    model_config = {
        "from_attributes": True
    }

class SubjectCreate(BaseModel):
    name: str
    periods_per_week: int
    session_type: str = "Theory"
    min_consecutive_periods: int = 1


class SubjectResponse(BaseModel):
    id: int
    name: str
    periods_per_week: int
    session_type: str
    min_consecutive_periods: int

    model_config = {
        "from_attributes": True
    }

class TeacherAssignmentCreate(BaseModel):
    teacher_id: int
    subject_id: int


class TeacherAssignmentResponse(BaseModel):
    id: int
    teacher_id: int
    subject_id: int

    model_config = {
        "from_attributes": True
    }

class TeacherMini(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }


class SubjectMini(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }


class TeacherAssignmentDetailedResponse(BaseModel):
    id: int
    teacher: TeacherMini
    subject: SubjectMini

    model_config = {
        "from_attributes": True
    }