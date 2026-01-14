from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database import Base

class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer, ForeignKey("events.id"))
    student_id = Column(Integer)
    rating = Column(Integer)
    comment = Column(String)
