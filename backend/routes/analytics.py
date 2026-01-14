from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from backend.database import SessionLocal
from backend.models.registration import Registration
from backend.models.feedback import Feedback

router = APIRouter(prefix="/analytics", tags=["Organizer Analytics"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/event/{event_id}")
def event_analytics(event_id: int, db: Session = Depends(get_db)):
    total_registrations = (
        db.query(func.count(Registration.id))
        .filter(Registration.event_id == event_id)
        .scalar()
    )

    avg_rating = (
        db.query(func.avg(Feedback.rating))
        .filter(Feedback.event_id == event_id)
        .scalar()
    )

    feedback_count = (
        db.query(func.count(Feedback.id))
        .filter(Feedback.event_id == event_id)
        .scalar()
    )

    return {
        "event_id": event_id,
        "total_registrations": total_registrations,
        "average_rating": round(avg_rating, 2) if avg_rating else None,
        "feedback_count": feedback_count
    }
