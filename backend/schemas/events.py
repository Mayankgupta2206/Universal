from pydantic import BaseModel

class EventCreate(BaseModel):
    title: str
    category: str

class EventResponse(EventCreate):
    id: int

    class Config:
        orm_mode = True
