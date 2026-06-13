"""Auth Router — JWT-based authentication"""
from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional
import jwt, os

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")
SECRET_KEY = os.getenv("SECRET_KEY", "careerai-secret-key-change-in-production")
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 60 * 24

# In-memory user store (replace with DB in production)
_users = {}


class RegisterRequest(BaseModel):
    email: str
    password: str
    full_name: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user: dict


def create_token(data: dict) -> str:
    payload = {**data, "exp": datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRE_MINUTES)}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_token(token: str = Depends(oauth2_scheme)) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(401, "Token expired")
    except Exception:
        raise HTTPException(401, "Invalid token")


@router.post("/register", summary="Register a new user")
def register(req: RegisterRequest):
    if req.email in _users:
        raise HTTPException(400, "Email already registered")
    _users[req.email] = {"email": req.email, "hashed_password": pwd_context.hash(req.password), "full_name": req.full_name}
    token = create_token({"sub": req.email, "name": req.full_name})
    return TokenResponse(access_token=token, token_type="bearer", user={"email": req.email, "full_name": req.full_name})


@router.post("/login", summary="Login with email and password")
def login(form: OAuth2PasswordRequestForm = Depends()):
    user = _users.get(form.username)
    if not user or not pwd_context.verify(form.password, user["hashed_password"]):
        raise HTTPException(401, "Invalid credentials")
    token = create_token({"sub": form.username, "name": user["full_name"]})
    return TokenResponse(access_token=token, token_type="bearer", user={"email": form.username, "full_name": user["full_name"]})


@router.get("/me", summary="Get current user")
def get_me(payload: dict = Depends(verify_token)):
    email = payload.get("sub")
    user = _users.get(email, {"email": email, "full_name": payload.get("name", "")})
    return {"email": user["email"], "full_name": user["full_name"]}
