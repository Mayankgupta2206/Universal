from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import SessionLocal
from backend.models.registration import Registration
from backend.models.event import Event

router = APIRouter(prefix="/profile", tags=["Student Profile"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/{student_id}")
def get_student_profile(student_id: int, db: Session = Depends(get_db)):
    registrations = (
        db.query(Event)
        .join(Registration, Event.id == Registration.event_id)
        .filter(Registration.student_id == student_id)
        .all()
    )

    return {
        "student_id": student_id,
        "registered_events": registrations
    }
