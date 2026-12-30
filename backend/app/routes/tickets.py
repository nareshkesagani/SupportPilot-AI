
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Literal

from app.auth import get_current_user, require_roles
from app.db import get_db_connection

router = APIRouter(prefix="/tickets", tags=["Tickets"])


# REQUEST MODEL: CREATE TICKET
class TicketCreate(BaseModel):
    subject: str = Field(min_length=3, max_length=255)
    description: str = Field(min_length=5)
    order_id: Optional[str] = None


# REQUEST MODEL: ASSIGN TICKET
class TicketAssign(BaseModel):
    assignee_id: Optional[int] = Field(default=None, gt=0)


# REQUEST MODEL: UPDATE TICKET STATUS
class TicketStatusUpdate(BaseModel):
    status: Literal["Open", "In Progress", "Resolved"]
    reason: Optional[str] = Field(default=None, max_length=500)


# CREATE NEW TICKET
@router.post("/")
def create_ticket(
    request: TicketCreate,
    current_user: dict = Depends(get_current_user)
):
    user_id = current_user["id"]

    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            if request.order_id:
                cursor.execute(
                    """
                    SELECT order_id
                    FROM orders
                    WHERE order_id = %s AND customer_id = %s
                    """,
                    (request.order_id.strip(), user_id)
                )

                if cursor.fetchone() is None:
                    raise HTTPException(
                        status_code=404,
                        detail="Order not found for this customer"
                    )

            cursor.execute(
                """
                INSERT INTO tickets (
                    customer_id,
                    order_id,
                    subject,
                    description
                )
                VALUES (%s, %s, %s, %s)
                RETURNING id, ticket_number, customer_id,
                          order_id, subject, description,
                          status, priority, category, created_at
                """,
                (
                    user_id,
                    request.order_id.strip() if request.order_id else None,
                    request.subject.strip(),
                    request.description.strip()
                )
            )

            row = cursor.fetchone()
            columns = [column.name for column in cursor.description]

    ticket = dict(zip(columns, row))

    return {
        "status": "success",
        "message": "Ticket created successfully",
        "ticket": ticket
    }


# GET ALL TICKETS
@router.get("/")
def get_tickets(current_user: dict = Depends(get_current_user)):
    user_id = current_user["id"]
    user_role = current_user["role"]

    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            if user_role == "customer":
                cursor.execute(
                    """
                    SELECT *
                    FROM tickets
                    WHERE customer_id = %s
                    ORDER BY created_at DESC
                    """,
                    (user_id,)
                )
            else:
                cursor.execute(
                    """
                    SELECT *
                    FROM tickets
                    ORDER BY created_at DESC
                    """
                )

            rows = cursor.fetchall()
            columns = [column.name for column in cursor.description]

    tickets = [
        dict(zip(columns, row))
        for row in rows
    ]

    return {
        "status": "success",
        "total": len(tickets),
        "tickets": tickets
    }


# GET ONE TICKET BY ID
@router.get("/{ticket_id}")
def get_ticket(
    ticket_id: int,
    current_user: dict = Depends(get_current_user)
):
    user_id = current_user["id"]
    user_role = current_user["role"]

    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            if user_role == "customer":
                cursor.execute(
                    """
                    SELECT *
                    FROM tickets
                    WHERE id = %s AND customer_id = %s
                    """,
                    (ticket_id, user_id)
                )
            else:
                cursor.execute(
                    """
                    SELECT *
                    FROM tickets
                    WHERE id = %s
                    """,
                    (ticket_id,)
                )

            row = cursor.fetchone()

            if row is None:
                raise HTTPException(
                    status_code=404,
                    detail="Ticket not found"
                )

            columns = [column.name for column in cursor.description]

    ticket = dict(zip(columns, row))

    return {
        "status": "success",
        "ticket": ticket
    }


# ASSIGN OR UNASSIGN A TICKET
@router.patch("/{ticket_id}/assign")
def assign_ticket(
    ticket_id: int,
    request: TicketAssign,
    current_user: dict = Depends(
        require_roles("support_team", "support_lead")
    )
):
    actor_id = current_user["id"]

    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(
                "SELECT assignee_id FROM tickets WHERE id = %s",
                (ticket_id,)
            )
            ticket = cursor.fetchone()

            if ticket is None:
                raise HTTPException(
                    status_code=404,
                    detail="Ticket not found"
                )

            old_assignee_id = ticket[0]

            # CHECK THAT THE NEW ASSIGNEE IS A STAFF MEMBER
            if request.assignee_id is not None:
                cursor.execute(
                    """
                    SELECT id, name, role
                    FROM users
                    WHERE id = %s
                      AND role IN ('support_team', 'support_lead')
                    """,
                    (request.assignee_id,)
                )

                assignee = cursor.fetchone()

                if assignee is None:
                    raise HTTPException(
                        status_code=404,
                        detail="Staff member not found"
                    )

            # UPDATE TICKET ASSIGNMENT
            cursor.execute(
                """
                UPDATE tickets
                SET assignee_id = %s,
                    updated_at = NOW()
                WHERE id = %s
                """,
                (request.assignee_id, ticket_id)
            )

            # RECORD ACTIVITY
            cursor.execute(
                """
                INSERT INTO ticket_activity (
                    ticket_id,
                    actor_id,
                    action,
                    old_value,
                    new_value
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    ticket_id,
                    actor_id,
                    "assignment_updated",
                    str(old_assignee_id) if old_assignee_id else "Unassigned",
                    str(request.assignee_id) if request.assignee_id else "Unassigned"
                )
            )

            # GET UPDATED ASSIGNEE DETAILS
            cursor.execute(
                """
                SELECT t.assignee_id, u.name AS assignee_name, u.role AS assignee_role
                FROM tickets t
                LEFT JOIN users u ON t.assignee_id = u.id
                WHERE t.id = %s
                """,
                (ticket_id,)
            )

            updated_ticket = cursor.fetchone()

    return {
        "status": "success",
        "message": "Ticket assignment updated successfully",
        "ticket_id": ticket_id,
        "assignee_id": updated_ticket[0],
        "assignee_name": updated_ticket[1],
        "assignee_role": updated_ticket[2]
    }


# UPDATE TICKET STATUS
@router.patch("/{ticket_id}/status")
def update_ticket_status(
    ticket_id: int,
    request: TicketStatusUpdate,
    current_user: dict = Depends(
        require_roles("support_team", "support_lead")
    )
):
    actor_id = current_user["id"]

    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT status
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

            old_status = ticket[0]
            new_status = request.status

            if old_status == new_status:
                return {
                    "status": "success",
                    "message": "Ticket already has this status",
                    "ticket_id": ticket_id,
                    "ticket_status": new_status
                }

            # REQUIRE A REASON WHEN REOPENING A RESOLVED TICKET
            if old_status == "Resolved" and new_status == "Open":
                if not request.reason or not request.reason.strip():
                    raise HTTPException(
                        status_code=422,
                        detail="Please provide a reason for reopening this ticket"
                    )

            cursor.execute(
                """
                UPDATE tickets
                SET status = %s,
                    updated_at = NOW()
                WHERE id = %s
                """,
                (new_status, ticket_id)
            )

            action = (
                "ticket_reopened"
                if old_status == "Resolved" and new_status == "Open"
                else "status_updated"
            )

            activity_new_value = new_status

            if action == "ticket_reopened":
                activity_new_value = (
                    f"Open - Reason: {request.reason.strip()}"
                )

            # RECORD STATUS CHANGE
            cursor.execute(
                """
                INSERT INTO ticket_activity (
                    ticket_id,
                    actor_id,
                    action,
                    old_value,
                    new_value
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    ticket_id,
                    actor_id,
                    action,
                    old_status,
                    activity_new_value
                )
            )

    return {
        "status": "success",
        "message": "Ticket status updated successfully",
        "ticket_id": ticket_id,
        "old_status": old_status,
        "new_status": new_status
    }
