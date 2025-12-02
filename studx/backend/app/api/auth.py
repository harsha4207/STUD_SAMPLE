from pydantic import BaseModel
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.api import deps
from app.core.security import validate_token, create_access_token

router = APIRouter()


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    role: str
    full_name: str


class RefreshRequest(BaseModel):
    refresh_token: str


@router.post("/login", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = deps.authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    tokens = deps.create_token_pair(user)
    return TokenResponse(
        **tokens,
        role=user.role,
        full_name=user.full_name,
    )


@router.post("/refresh", response_model=TokenResponse)
def refresh(payload: RefreshRequest):
    decoded = validate_token(payload.refresh_token, refresh=True)
    if not decoded:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")
    user_id = decoded.get("sub")
    user = next((u for u in deps.demo_users.values() if str(u.id) == str(user_id)), None)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    new_access = create_access_token(str(user.id), {"role": user.role, "name": user.full_name})
    return TokenResponse(
        access_token=new_access,
        refresh_token=payload.refresh_token,
        role=user.role,
        full_name=user.full_name,
    )
