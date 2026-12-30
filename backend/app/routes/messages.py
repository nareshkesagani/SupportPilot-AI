
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.auth import get_current_user
from app.db import get_db_connection

router = APIRouter(prefix="/tickets", tags=["Ticket Messages"])


# REQUEST MODEL
class MessageCreate(BaseModel):
    body: str = Field(min_length=1, max_length=5000)


# CHECK TICKET ACCESS
def check_ticket_access(cursor, ticket_id: int, current_user: dict):
    user_id = current_user["id"]
    user_role = current_user["role"]

    if user_role == "customer":
        cursor.execute(
            """
            SELECT id
            FROM tickets
            WHERE id = %s AND customer_id = %s
            """,
            (ticket_id, user_id)
        )
    else:
        cursor.execute(
            """
            SELECT id
            FROM tickets
            WHERE id = %s
            """,
            (ticket_id,)
        )

    ticket = cursor.fetchone()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )


# GET ALL MESSAGES FOR A TICKET
@router.get("/{ticket_id}/messages")
def get_messages(
    ticket_id: int,
    current_user: dict = Depends(get_current_user)
):
    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            check_ticket_access(cursor, ticket_id, current_user)

            cursor.execute(
                """
                SELECT
                    m.id,
                    m.ticket_id,
                    m.sender_id,
                    u.name AS sender_name,
                    u.role AS sender_role,
                    m.body,
                    m.sent_at
                FROM messages m
                JOIN users u ON m.sender_id = u.id
                WHERE m.ticket_id = %s
                ORDER BY m.sent_at ASC, m.id ASC
                """,
                (ticket_id,)
            )

            rows = cursor.fetchall()
            columns = [column.name for column in cursor.description]

    messages = [
        dict(zip(columns, row))
        for row in rows
    ]

    return {
        "status": "success",
        "total": len(messages),
        "messages": messages
    }


# SEND A MESSAGE
@router.post("/{ticket_id}/messages")
def create_message(
    ticket_id: int,
    request: MessageCreate,
    current_user: dict = Depends(get_current_user)
):
    body = request.body.strip()

    if not body:
        raise HTTPException(
            status_code=422,
            detail="Message cannot be empty"
        )

    user_id = current_user["id"]

    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            check_ticket_access(cursor, ticket_id, current_user)

            cursor.execute(
                """
                INSERT INTO messages (
                    ticket_id,
                    sender_id,
                    body,
                    sent_at
                )
                VALUES (%s, %s, %s, NOW())
                RETURNING id, ticket_id, sender_id, body, sent_at
                """,
                (ticket_id, user_id, body)
            )

            row = cursor.fetchone()
            columns = [column.name for column in cursor.description]

    message = dict(zip(columns, row))

    return {
        "status": "success",
        "message": "Message sent successfully",
        "data": message
    }
