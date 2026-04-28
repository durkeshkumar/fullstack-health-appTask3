from fastapi import APIRouter
from utils.auth import create_access_token

router = APIRouter()

@router.post("/login")
def login(username: str, password: str):
    # simple check (demo)
    if username == "admin" and password == "admin":
        token = create_access_token({"sub": username})
        return {"access_token": token}
    return {"error": "Invalid credentials"}