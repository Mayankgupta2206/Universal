from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from backend.database import SessionLocal
from backend.models.registration import Registration
from backend.models.event import Event

router = APIRouter(prefix="/recommendations", tags=["AI Recommendations"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/{student_id}")
def recommend_events(student_id: int, db: Session = Depends(get_db)):
    # Find most attended category
    category = (
        db.query(Event.category)
        .join(Registration, Event.id == Registration.event_id)
        .filter(Registration.student_id == student_id)
        .group_by(Event.category)
        .order_by(func.count(Event.id).desc())
        .first()
    )

    if not category:
        return {"recommendations": []}

    preferred_category = category[0]

    # Get events from preferred category not yet registered
    registered_event_ids = (
        db.query(Registration.event_id)
        .filter(Registration.student_id == student_id)
        .subquery()
    )

    recommendations = (
        db.query(Event)
        .filter(Event.category == preferred_category)
        .filter(~Event.id.in_(registered_event_ids))
        .all()
    )

    return {
        "student_id": student_id,
        "preferred_category": preferred_category,
        "recommendations": recommendations
    }
