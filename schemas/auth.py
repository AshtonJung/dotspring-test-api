from pydantic import BaseModel
from typing import Optional


class RegisterRequest(BaseModel):
    username: str
    password: str
    email: Optional[str] = None


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    username: str


class MeResponse(BaseModel):
    id: int
    username: str
    email: Optional[str] = None


class GoogleAuthRequest(BaseModel):
    google_sub: str     # Google 고유 ID
    email: str
    name: str           # 표시 이름 → username으로 사용
