from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import app.schemas as schemas
import app.crud as crud

from app.database import get_db

router = APIRouter()


# ==========================================
# User Registration
# ==========================================
@router.post("/register", response_model=schemas.UserResponse)
def register_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    # Check if username already exists
    existing_user = crud.get_user_by_username(db, user.username)

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    return crud.create_user(db, user)


# ==========================================
# User Login
# ==========================================
@router.post("/login")
def login(
    request: schemas.LoginRequest,
    db: Session = Depends(get_db)
):
    user = crud.authenticate_user(
        db,
        request.username,
        request.password
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return {
        "message": "Login Successful",
        "username": user.username,
        "role": user.role
    }