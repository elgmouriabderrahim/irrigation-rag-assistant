import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.security import decode_token
from app.db.database import get_db
from app.db.models import User

bearer = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> User:
    error = HTTPException(401, "Invalid or missing token", {"WWW-Authenticate": "Bearer"})
    if credentials is None:
        raise error
    try:
        user_id = decode_token(credentials.credentials)
    except jwt.InvalidTokenError:
        raise error
    user = db.get(User, user_id)
    if user is None:
        raise error
    if not user.is_active:
        raise HTTPException(403, "Inactive user")
    return user
