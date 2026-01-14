from fastapi import FastAPI

from backend.database import engine, Base
from backend.routes.events import router as events_router
from backend.routes.registrations import router as registrations_router
from backend.routes.profile import router as profile_router
from backend.routes.feedback import router as feedback_router
from backend.routes.analytics import router as analytics_router
from backend.routes.recommendations import router as recommendations_router
from backend.routes.chatbot import router as chatbot_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Campus Event Platform")

app.include_router(events_router)
app.include_router(profile_router)
app.include_router(registrations_router)
app.include_router(feedback_router)
app.include_router(analytics_router)
app.include_router(recommendations_router)
app.include_router(chatbot_router)

@app.get("/")
def root():
    return {"message": "Backend running successfully"}
