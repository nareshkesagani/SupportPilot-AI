
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import jwt
from dotenv import load_dotenv
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.db import get_db_connection


# Load private settings from backend/.env
ENV_FILE = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(ENV_FILE)

# JWT configuration
SESSION_SECRET = os.getenv("SESSION_SECRET")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Read Bearer token from incoming requests
bearer_scheme = HTTPBearer()


def create_access_token(user_id: int) -> str:
    """Create a JWT access token."""

    if not SESSION_SECRET:
        raise RuntimeError("SESSION_SECRET is missing from backend/.env")

    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    }

    return jwt.encode(
        payload,
        SESSION_SECRET,
        algorithm=ALGORITHM
    )


def get_user_id_from_token(token: str) -> int:
    """Verify JWT and return the user ID."""

    if not SESSION_SECRET:
        raise RuntimeError("SESSION_SECRET is missing from backend/.env")

    payload = jwt.decode(
        token,
        SESSION_SECRET,
        algorithms=[ALGORITHM]
    )

    return int(payload["sub"])


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)
):
    """Authenticate request and retrieve the current database user."""

    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired authentication token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    token = credentials.credentials

    try:
        user_id = get_user_id_from_token(token)
    except (jwt.InvalidTokenError, ValueError, TypeError):
        raise credentials_error

    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, email, role
                FROM users
                WHERE id = %s
                """,
                (user_id,)
            )

            user = cursor.fetchone()

    if not user:
        raise credentials_error

    return {
        "id": user[0],
        "name": user[1],
        "email": user[2],
        "role": user[3]
    }


def require_roles(*allowed_roles: str):
    """Allow access only to users with permitted roles."""

    def role_checker(current_user: dict = Depends(get_current_user)):

        if current_user["role"] not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to access this resource"
            )

        return current_user

    return role_checker
