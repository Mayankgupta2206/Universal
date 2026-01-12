from pydantic import BaseModel

class RegistrationCreate(BaseModel):
    event_id: int
    student_id: int
