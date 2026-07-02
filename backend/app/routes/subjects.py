from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Subject
from app.schemas import SubjectCreate, SubjectResponse

router = APIRouter(prefix="/subjects", tags=["Subjects"])


@router.post("/", response_model=SubjectResponse)
def create_subject(subject: SubjectCreate, db: Session =Depends(get_db)):

    existing = db.query(Subject).filter(
        Subject.name == subject.name
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Subject already exists."
        )

    new_subject = Subject(
        name=subject.name,
        periods_per_week=subject.periods_per_week,
        session_type=subject.session_type,
        min_consecutive_periods=subject.min_consecutive_periods
    )

    db.add(new_subject)
    db.commit()
    db.refresh(new_subject)

    return new_subject


@router.get("/", response_model=list[SubjectResponse])
def get_subjects(db: Session = Depends(get_db)):
    return db.query(Subject).all()