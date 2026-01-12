from fastapi import APIRouter

router = APIRouter(prefix="/registrations", tags=["Registrations"])

@router.post("/")
def register_event():
    return {"message": "Registration endpoint working"}
