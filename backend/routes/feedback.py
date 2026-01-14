from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import SessionLocal
from backend.models.feedback import Feedback
from backend.schemas.feedback import FeedbackCreate

router = APIRouter(prefix="/feedback", tags=["Feedback"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def submit_feedback(data: FeedbackCreate, db: Session = Depends(get_db)):
    fb = Feedback(
        event_id=data.event_id,
        student_id=data.student_id,
        rating=data.rating,
        comment=data.comment
    )
    db.add(fb)
    db.commit()
    return {"message": "Feedback submitted successfully"}

@router.get("/{event_id}")
def get_feedback(event_id: int, db: Session = Depends(get_db)):
    return db.query(Feedback).filter(Feedback.event_id == event_id).all()
