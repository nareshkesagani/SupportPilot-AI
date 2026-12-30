
from app.db import get_db_connection


TICKETS = [
    # ticket number, customer, assignee, order, subject, description,
    # status, priority, category, customer message, staff reply

    (
        "T-101", "anaya@northstar.demo", "arun@northstar.demo",
        "O-701", "Where is my order?",
        "I placed my order but cannot see the latest delivery update.",
        "Open", "medium", "delivery",
        "Could you please check my order status?",
        "Hello Anaya, we will check the latest order information for you."
    ),
    (
        "T-102", "ravi@northstar.demo", "meera@northstar.demo",
        "O-702", "Delivery tracking issue",
        "The tracking page is not showing a recent update.",
        "In progress", "high", "delivery",
        "My tracking information has not changed. Please help.",
        "Hello Ravi, we are reviewing the tracking information."
    ),
    (
        "T-103", "anaya@northstar.demo", None,
        "O-701", "Request to cancel order",
        "I want to cancel my travel backpack order because it has not shipped.",
        "Open", "high", "cancellation",
        "I would like to cancel order O-701 because it has not shipped. Can you help?",
        None
    ),
    (
        "T-104", "ravi@northstar.demo", "arun@northstar.demo",
        "O-703", "Refund status inquiry",
        "I returned an item and want to understand the refund process.",
        "In progress", "medium", "refund",
        "Could you explain how long a refund normally takes?",
        "Hello Ravi, we can help explain the refund process."
    ),
    (
        "T-105", "anaya@northstar.demo", "meera@northstar.demo",
        "O-703", "Damaged product received",
        "The coffee mug arrived with visible damage.",
        "Open", "high", "other",
        "My coffee mug arrived damaged. What should I do?",
        "Sorry to hear that, Anaya. We will review your concern."
    ),
    (
        "T-106", "ravi@northstar.demo", None,
        None, "Unable to log in",
        "I cannot access my Northstar Shop account.",
        "Open", "high", "account",
        "I am unable to log in even with my usual credentials.",
        None
    ),
    (
        "T-107", "anaya@northstar.demo", "arun@northstar.demo",
        None, "Change email address",
        "I want to update the email address associated with my account.",
        "Resolved", "low", "account",
        "How can I change my registered email address?",
        "You can review the account settings to manage your email details."
    ),
    (
        "T-108", "ravi@northstar.demo", "meera@northstar.demo",
        "O-702", "Order delivery delay",
        "My dispatched order has not arrived as expected.",
        "In progress", "high", "delivery",
        "My order is delayed. Can you check it?",
        "We are checking the available order information."
    ),
    (
        "T-109", "anaya@northstar.demo", None,
        "O-704", "Product information request",
        "I would like more information about a laptop sleeve.",
        "Open", "low", "other",
        "Can you provide more details about this product?",
        None
    ),
    (
        "T-110", "ravi@northstar.demo", "arun@northstar.demo",
        None, "Payment confirmation",
        "I want to confirm whether my payment was recorded.",
        "Resolved", "medium", "other",
        "How can I confirm that my payment was successful?",
        "Please check the order confirmation information in your account."
    ),
    (
        "T-111", "anaya@northstar.demo", "meera@northstar.demo",
        None, "Password reset help",
        "I need help resetting my account password.",
        "Open", "medium", "account",
        "I forgot my password. How do I reset it?",
        "We can guide you through the password reset process."
    ),
    (
        "T-112", "ravi@northstar.demo", None,
        "O-702", "Request for delivery update",
        "I need an update about my dispatched order.",
        "Open", "medium", "delivery",
        "Please share the latest update for my order.",
        None
    ),
    (
        "T-113", "anaya@northstar.demo", "arun@northstar.demo",
        "O-703", "Return policy question",
        "I want to understand the store's return policy.",
        "In progress", "low", "refund",
        "What is the return policy for products?",
        "We can help you understand the applicable return policy."
    ),
    (
        "T-114", "ravi@northstar.demo", "meera@northstar.demo",
        None, "Account profile issue",
        "My profile information does not appear correctly.",
        "Open", "medium", "account",
        "Some of my account details are not displaying correctly.",
        "We will review the account information issue."
    ),
    (
        "T-115", "anaya@northstar.demo", None,
        None, "Incorrect contact information",
        "I noticed incorrect contact information in my profile.",
        "Open", "low", "account",
        "How can I correct my contact information?",
        None
    ),
    (
        "T-116", "ravi@northstar.demo", "arun@northstar.demo",
        "O-704", "Product size clarification",
        "I need clarification about the dimensions of a laptop sleeve.",
        "Resolved", "low", "other",
        "Can you confirm the product dimensions?",
        "Please refer to the product details for the listed dimensions."
    ),
    (
        "T-117", "anaya@northstar.demo", "meera@northstar.demo",
        "O-701", "Cancellation policy question",
        "I want to understand the cancellation policy for my order.",
        "In progress", "medium", "cancellation",
        "Can you explain the cancellation policy?",
        "We can explain the policy, but no order changes have been made."
    ),
    (
        "T-118", "ravi@northstar.demo", None,
        None, "Website page not loading",
        "The shop page is not loading properly on my device.",
        "Open", "medium", "other",
        "The website page keeps loading without opening.",
        None
    ),
    (
        "T-119", "anaya@northstar.demo", "arun@northstar.demo",
        "O-703", "Refund eligibility question",
        "I want to know whether my purchase may qualify for a refund.",
        "Open", "medium", "refund",
        "Could you explain the refund eligibility requirements?",
        "We can help you review the applicable refund policy."
    ),
    (
        "T-120", "ravi@northstar.demo", "meera@northstar.demo",
        None, "Duplicate order concern",
        "I am concerned that I may have placed an order twice.",
        "In progress", "high", "other",
        "I think I may have accidentally placed the same order twice.",
        "We will review the available order records."
    ),
    (
        "T-121", "anaya@northstar.demo", None,
        None, "Notification not received",
        "I did not receive an expected account notification.",
        "Open", "low", "account",
        "I have not received a notification about my account.",
        None
    ),
    (
        "T-122", "ravi@northstar.demo", "arun@northstar.demo",
        "O-702", "Order status clarification",
        "I want to understand what the dispatched status means.",
        "Resolved", "low", "delivery",
        "What does dispatched mean for my order?",
        "It means the order has been sent out for delivery."
    ),
    (
        "T-123", "anaya@northstar.demo", "meera@northstar.demo",
        None, "Unable to update profile",
        "I am unable to save changes to my profile.",
        "In progress", "medium", "account",
        "My profile changes are not being saved.",
        "We are reviewing the profile update issue."
    ),
    (
        "T-124", "ravi@northstar.demo", None,
        "O-704", "Product availability question",
        "I want to ask about the availability of a product.",
        "Open", "low", "other",
        "Can you tell me whether this product is available?",
        None
    ),
    (
        "T-125", "anaya@northstar.demo", "arun@northstar.demo",
        "O-701", "Order processing time",
        "I want to know why my order is still processing.",
        "Open", "medium", "delivery",
        "My order still shows processing. Could you explain?",
        "We can help explain the current order status."
    ),
]


def seed_tickets():
    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            # Load existing users and their database IDs.
            cursor.execute("SELECT id, email FROM users")
            users = {
                email: user_id
                for user_id, email in cursor.fetchall()
            }

            required_emails = {
                "anaya@northstar.demo",
                "ravi@northstar.demo",
                "arun@northstar.demo",
                "meera@northstar.demo",
            }

            missing = required_emails - set(users)

            if missing:
                raise RuntimeError(
                    f"Required demo users are missing: {missing}"
                )

            created = 0
            skipped = 0

            for ticket in TICKETS:
                (
                    ticket_number,
                    customer_email,
                    assignee_email,
                    order_id,
                    subject,
                    description,
                    status,
                    priority,
                    category,
                    customer_message,
                    staff_reply,
                ) = ticket

                # Prevent duplicate tickets if this script is run again.
                cursor.execute(
                    """
                    SELECT id
                    FROM tickets
                    WHERE ticket_number = %s
                    """,
                    (ticket_number,),
                )

                if cursor.fetchone():
                    skipped += 1
                    continue

                customer_id = users[customer_email]
                assignee_id = (
                    users[assignee_email]
                    if assignee_email
                    else None
                )

                cursor.execute(
                    """
                    INSERT INTO tickets (
                        ticket_number,
                        customer_id,
                        assignee_id,
                        order_id,
                        subject,
                        description,
                        status,
                        priority,
                        category
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                    RETURNING id
                    """,
                    (
                        ticket_number,
                        customer_id,
                        assignee_id,
                        order_id,
                        subject,
                        description,
                        status,
                        priority,
                        category,
                    ),
                )

                ticket_id = cursor.fetchone()[0]

                # Add the customer's initial message.
                cursor.execute(
                    """
                    INSERT INTO messages (
                        ticket_id,
                        sender_id,
                        body
                    )
                    VALUES (%s, %s, %s)
                    """,
                    (ticket_id, customer_id, customer_message),
                )

                # Add a staff reply only when one is provided.
                if staff_reply and assignee_id:
                    cursor.execute(
                        """
                        INSERT INTO messages (
                            ticket_id,
                            sender_id,
                            body
                        )
                        VALUES (%s, %s, %s)
                        """,
                        (ticket_id, assignee_id, staff_reply),
                    )

                created += 1
                print(f"Created ticket: {ticket_number}")

    print("\nTicket seeding completed.")
    print(f"New tickets created: {created}")
    print(f"Existing tickets skipped: {skipped}")


if __name__ == "__main__":
    seed_tickets()
