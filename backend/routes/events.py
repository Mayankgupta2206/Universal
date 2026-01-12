from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends

from backend.database import SessionLocal
from backend.models.event import Event
from backend.schemas.events import EventCreate, EventResponse

router = APIRouter(prefix="/events", tags=["Events"])

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CREATE EVENT
@router.post("/", response_model=EventResponse)
def create_event(event: EventCreate, db: Session = Depends(get_db)):
    new_event = Event(
        title=event.title,
        category=event.category
    )
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event

# LIST ALL EVENTS
@router.get("/", response_model=list[EventResponse])
def get_events(db: Session = Depends(get_db)):
    return db.query(Event).all()

# FILTER EVENTS BY CATEGORY
@router.get("/search", response_model=list[EventResponse])
def search_events(category: str, db: Session = Depends(get_db)):
    return db.query(Event).filter(Event.category == category).all()
