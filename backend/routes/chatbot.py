from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import SessionLocal
from backend.models.event import Event

router = APIRouter(prefix="/chatbot", tags=["AI Chatbot"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def chatbot(query: dict, db: Session = Depends(get_db)):
    message = query.get("message", "").lower()

    if "technical" in message:
        events = db.query(Event).filter(Event.category == "Technical").all()
        return {"reply": "Here are technical events", "events": events}

    if "cultural" in message:
        events = db.query(Event).filter(Event.category == "Cultural").all()
        return {"reply": "Here are cultural events", "events": events}

    if "upcoming" in message or "events" in message:
        events = db.query(Event).all()
        return {"reply": "Here are upcoming events", "events": events}

    if "help" in message:
        return {
            "reply": (
                "You can ask me things like:\n"
                "- Show technical events\n"
                "- Upcoming events\n"
                "- Cultural events"
            )
        }

    return {"reply": "Sorry, I didn't understand. Try asking about events or categories."}
