from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.security import verify_password, create_access_token, create_refresh_token, validate_token
from app.db.session import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


class DemoUser:
    def __init__(self, user_id: int, username: str, role: str, full_name: str, password: str):
        from app.core.security import get_password_hash

        self.id = user_id
        self.username = username
        self.role = role
        self.full_name = full_name
        self.hashed_password = get_password_hash(password)


demo_users = {
    "admin": DemoUser(1, "admin", "admin", "Admin One", "admin123"),
    "faculty": DemoUser(2, "faculty", "faculty", "Faculty One", "faculty123"),
    "student": DemoUser(3, "student", "student", "Student One", "student123"),
}


def authenticate_user(username: str, password: str) -> DemoUser | None:
    user = demo_users.get(username)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


def create_token_pair(user: DemoUser) -> dict:
    access = create_access_token(str(user.id), {"role": user.role, "name": user.full_name})
    refresh = create_refresh_token(str(user.id))
    return {"access_token": access, "refresh_token": refresh, "token_type": "bearer"}


def get_current_user(token: str = Depends(oauth2_scheme)) -> DemoUser:
    payload = validate_token(token)
    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    user_id = int(payload.get("sub", 0))
    for user in demo_users.values():
        if user.id == user_id:
            return user
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")


def require_role(role: str):
    def inner(user: DemoUser = Depends(get_current_user)) -> DemoUser:
        if user.role != role:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
        return user

    return inner


def get_faculty_user(user: DemoUser = Depends(require_role("faculty"))) -> DemoUser:
    return user


def get_admin_user(user: DemoUser = Depends(require_role("admin"))) -> DemoUser:
    return user


def get_student_user(user: DemoUser = Depends(require_role("student"))) -> DemoUser:
    return user
