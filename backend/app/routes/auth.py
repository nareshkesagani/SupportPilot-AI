
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.db import get_db_connection
from app.security import verify_password
from app.auth import create_access_token


router = APIRouter(prefix="/auth", tags=["Authentication"])


class LoginRequest(BaseModel):
    email: str
    password: str = Field(min_length=1)
    role: Literal["customer", "support_team", "support_lead"]


@router.post("/login")
def login(request: LoginRequest):

    # Find the user by email
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, email, password_hash, role
                FROM users
                WHERE email = %s
                """,
                (request.email.strip().lower(),)
            )

            user = cursor.fetchone()

    # Reject unknown email
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    user_id, name, email, password_hash, actual_role = user

    # Verify password
    if not verify_password(request.password, password_hash):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # Verify selected role against database role
    if request.role != actual_role:
        raise HTTPException(
            status_code=403,
            detail="Selected role does not match this account"
        )

    # Generate JWT token
    access_token = create_access_token(user_id)

    return {
        "status": "success",
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user_id,
            "name": name,
            "email": email,
            "role": actual_role
        }
    }
