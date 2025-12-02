from datetime import datetime, timedelta, timezone
from typing import Any, Dict

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import get_settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def create_token(data: Dict[str, Any], expires_minutes: int, secret: str) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, secret, algorithm="HS256")


def create_access_token(subject: str, additional_claims: Dict[str, Any] | None = None) -> str:
    settings = get_settings()
    data = {"sub": subject}
    if additional_claims:
        data.update(additional_claims)
    return create_token(data, settings.access_token_expire_minutes, settings.jwt_secret)


def create_refresh_token(subject: str) -> str:
    settings = get_settings()
    return create_token({"sub": subject}, settings.refresh_token_expire_minutes, settings.jwt_refresh_secret)


def decode_access_token(token: str) -> Dict[str, Any]:
    settings = get_settings()
    return jwt.decode(token, settings.jwt_secret, algorithms=["HS256"])


def decode_refresh_token(token: str) -> Dict[str, Any]:
    settings = get_settings()
    return jwt.decode(token, settings.jwt_refresh_secret, algorithms=["HS256"])


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def validate_token(token: str, refresh: bool = False) -> Dict[str, Any] | None:
    try:
        return (
            decode_refresh_token(token)
            if refresh
            else decode_access_token(token)
        )
    except JWTError:
        return None
