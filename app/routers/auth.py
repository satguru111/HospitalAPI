from fastapi import APIRouter, HTTPException

from app.schemas import LoginRequest, TokenResponse

router = APIRouter()


@router.post("/login", response_model=TokenResponse)
def login(user: LoginRequest):

    if user.username == "admin" and user.password == "admin123":

        return {
            "access_token": "demo-token-123456",
            "token_type": "bearer"
        }

    raise HTTPException(
        status_code=401,
        detail="Invalid username or password"
    )