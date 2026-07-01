from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from service import hash_password, create_access_token, verify_token, generate_api_key

router = APIRouter()


class RegisterRequest(BaseModel):
    email: str
    password: str
    name: Optional[str] = None


class LoginRequest(BaseModel):
    email: str
    password: str


class VerifyRequest(BaseModel):
    token: str


@router.post("/register")
async def register(body: RegisterRequest):
    hashed = hash_password(body.password)
    api_key = generate_api_key()
    # TODO: persist to db — User(email=body.email, hashed_password=hashed, api_key=api_key)
    return {"message": "User registered", "email": body.email}


@router.post("/login")
async def login(body: LoginRequest):
    # TODO: fetch user from db by email, call verify_password(body.password, user.hashed_password)
    token = create_access_token(user_id="placeholder-id", email=body.email)
    return {"access_token": token, "token_type": "bearer"}


@router.post("/verify")
async def verify(body: VerifyRequest):
    user = verify_token(body.token)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return user


@router.post("/api-key")
async def create_api_key_route():
    key = generate_api_key()
    # TODO: persist key to db
    return {"api_key": key}
