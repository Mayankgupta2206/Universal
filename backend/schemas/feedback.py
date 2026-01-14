from pydantic import BaseModel

class FeedbackCreate(BaseModel):
    event_id: int
    student_id: int
    rating: int
    comment: str