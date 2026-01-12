from fastapi import FastAPI

from backend.database import engine, Base
from backend.routes.events import router as events_router
from backend.routes.registrations import router as registrations_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Campus Event Platform")

app.include_router(events_router)
app.include_router(registrations_router)

@app.get("/")
def root():
    return {"message": "Backend running successfully"}
