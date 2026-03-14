from fastapi import APIRouter, HTTPException
from app.core.database import db
from app.core.security import hash_password, verify_password, create_access_token
from app.models.user import UserCreate, UserLogin, Token

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=Token)
async def register(user: UserCreate):

    existing_username = await db.users.find_one({"username": user.username})
    if existing_username:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    existing_email = await db.users.find_one({"email": user.email})
    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    if len(user.password) < 8:
        raise HTTPException(
            status_code=400,
            detail="Password must be at least 8 characters"
        )

    if len(user.password) > 72:
        raise HTTPException(
            status_code=400,
            detail="Password cannot exceed 72 characters"
        )

    hashed_password = hash_password(user.password[:72])

    await db.users.insert_one({
        "username": user.username,
        "email": user.email,
        "password": hashed_password
    })

    token = create_access_token(user.username)

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@router.post("/login", response_model=Token)
async def login(user: UserLogin):

    db_user = await db.users.find_one({"username": user.username})

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = create_access_token(user.username)

    return {
        "access_token": token,
        "token_type": "bearer"
    }