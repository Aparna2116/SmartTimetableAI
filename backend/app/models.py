from sqlalchemy import Column, Integer, String
from app.database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    designation = Column(String, nullable=True)
    max_periods_per_day = Column(Integer, default=5)

class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    periods_per_week = Column(Integer, nullable=False)
    session_type = Column(String, default="Theory")  # Theory, Lab, Seminar, Project
    min_consecutive_periods = Column(Integer, default=1)

class TeacherAssignment(Base):
    __tablename__ = "teacher_assignments"

    id = Column(Integer, primary_key=True, index=True)

    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"))

    teacher = relationship("Teacher")
    subject = relationship("Subject")

class TimetableEntry(Base):
    __tablename__ = "timetable_entries"

    id = Column(Integer, primary_key=True, index=True)

    day = Column(String, nullable=False)

    period = Column(Integer, nullable=False)

    time = Column(String, nullable=False)

    subject = Column(String, nullable=False)

    teacher = Column(String, nullable=False)