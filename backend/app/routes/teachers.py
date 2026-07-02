from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Teacher
from app.schemas import TeacherCreate, TeacherResponse

router = APIRouter(prefix="/teachers", tags=["Teachers"])


@router.post("/", response_model=TeacherResponse)
def create_teacher(teacher: TeacherCreate, db: Session = Depends(get_db)):
    existing = db.query(Teacher).filter(
        Teacher.email == teacher.email
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already exists."
        )

    new_teacher = Teacher(
        name=teacher.name,
        email=teacher.email,
        designation=teacher.designation,
        max_periods_per_day=teacher.max_periods_per_day
    )

    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)

    return new_teacher


@router.get("/", response_model=list[TeacherResponse])
def get_teachers(db: Session = Depends(get_db)):
    return db.query(Teacher).all()