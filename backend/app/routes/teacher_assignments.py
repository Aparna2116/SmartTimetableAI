from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import TeacherAssignment
from app.schemas import (
    TeacherAssignmentCreate,
    TeacherAssignmentDetailedResponse
)

router = APIRouter(prefix="/assignments", tags=["Teacher Assignments"])


@router.post("/", response_model=TeacherAssignmentDetailedResponse)
def create_assignment(
    assignment: TeacherAssignmentCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(TeacherAssignment).filter(
        TeacherAssignment.teacher_id == assignment.teacher_id,
        TeacherAssignment.subject_id == assignment.subject_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="This teacher is already assigned to this subject."
        )

    new_assignment = TeacherAssignment(
        teacher_id=assignment.teacher_id,
        subject_id=assignment.subject_id
    )

    db.add(new_assignment)
    db.commit()
    db.refresh(new_assignment)

    return new_assignment


@router.get("/", response_model=list[TeacherAssignmentDetailedResponse])
def get_assignments(db: Session = Depends(get_db)):
    return db.query(TeacherAssignment).all()