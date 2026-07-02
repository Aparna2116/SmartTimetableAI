from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Subject, TeacherAssignment, TimetableEntry
from app.scheduling.validator import validate_total_periods
from app.scheduling.generator import generate_timetable as generate_engine_timetable

router = APIRouter(
    prefix="/timetable",
    tags=["Timetable"]
)


@router.get("/validate")
def validate_timetable(db: Session = Depends(get_db)):
    subjects = db.query(Subject).all()
    return validate_total_periods(subjects)


@router.get("/generate")
def generate_timetable_route(db: Session = Depends(get_db)):
    assignments = db.query(TeacherAssignment).all()
    subjects = [assignment.subject for assignment in assignments]

    validation = validate_total_periods(subjects)

    if not validation["is_valid"]:
        return {
            "message": "Timetable generation failed.",
            "details": validation
        }

    teacher_map = {
        assignment.subject.name: assignment.teacher.name
        for assignment in assignments
    }

    result = generate_engine_timetable(subjects)

    for day, slots in result["timetable"].items():
        for slot in slots:
            subject_name = slot["subject"]
            slot["teacher"] = teacher_map.get(subject_name)

    db.query(TimetableEntry).delete()

    for day, slots in result["timetable"].items():
        for slot in slots:
            entry = TimetableEntry(
                day=day,
                period=slot["period"],
                time=slot["time"],
                subject=slot["subject"],
                teacher=slot["teacher"]
            )
            db.add(entry)

    db.commit()

    result["message"] = "Timetable generated and saved successfully."

    return result

@router.get("/saved")
def get_saved_timetable(db: Session = Depends(get_db)):

    entries = db.query(TimetableEntry).order_by(
        TimetableEntry.day,
        TimetableEntry.period
    ).all()

    timetable = {}

    for entry in entries:

        if entry.day not in timetable:
            timetable[entry.day] = []

        timetable[entry.day].append({
            "period": entry.period,
            "time": entry.time,
            "subject": entry.subject,
            "teacher": entry.teacher
        })

    return timetable