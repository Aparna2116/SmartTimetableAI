from fastapi import FastAPI
from app.routes import teacher_assignments
from app.database import engine, Base
from app import models
from app.routes import teachers, subjects, teacher_assignments, timetable
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SmartTimetable AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(teachers.router)
app.include_router(subjects.router)
app.include_router(teacher_assignments.router)
app.include_router(timetable.router)

@app.get("/")
def home():
    return {"message": "SmartTimetable AI backend is running"}