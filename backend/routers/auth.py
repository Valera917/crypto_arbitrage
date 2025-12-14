from fastapi import APIRouter, Depends, HTTPException, status, Request
from datetime import timedelta

from models import UserCreate, UserLogin, User, Token, AlertSettings
from utils.auth_utils import (
    verify_password, get_password_hash,
    create_access_token, get_current_user
)
from config import ACCESS_TOKEN_EXPIRE_MINUTES

router = APIRouter()

@router.post("/register", response_model=Token)
async def register(user_data: UserCreate, request: Request):
    """Register a new user"""
    db = request.app.state.db

    # Check if user already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Create new user
    hashed_password = get_password_hash(user_data.password)
    user = User(
        email=user_data.email,
        hashed_password=hashed_password
    )

    # Save to database
    user_dict = user.model_dump()
    user_dict['created_at'] = user_dict['created_at'].isoformat()
    await db.users.insert_one(user_dict)

    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_email": user.email
    }

@router.post("/login", response_model=Token)
async def login(user_data: UserLogin, request: Request):
    """Login user"""
    db = request.app.state.db

    # Find user
    user = await db.users.find_one({"email": user_data.email}, {"_id": 0})
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # Verify password
    if not verify_password(user_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["email"]},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_email": user["email"]
    }

@router.get("/me")
async def get_me(current_user: User = Depends(get_current_user)):
    """Get current user information"""
    return {
        "email": current_user.email,
        "alert_settings": current_user.alert_settings,
        "created_at": current_user.created_at
    }

@router.put("/settings")
async def update_settings(
        settings: AlertSettings,
        current_user: User = Depends(get_current_user),
        request: Request = None
):
    """Update user alert settings"""
    db = request.app.state.db

    await db.users.update_one(
        {"email": current_user.email},
        {"$set": {"alert_settings": settings.model_dump()}}
    )

    return {
        "message": "Settings updated successfully",
        "settings": settings
    }