from typing import Any
from pydantic import BaseModel, EmailStr


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class ReportPreviewRequest(BaseModel):
    dataset_key: str
    dimensions: list[str] = []
    measures: list[dict[str, Any]] = []
    filters: list[dict[str, Any]] = []
    limit: int = 200
