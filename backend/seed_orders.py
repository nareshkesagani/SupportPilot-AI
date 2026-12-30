
from app.db import get_db_connection

DEMO_ORDERS = [
    {
        "order_id": "O-701",
        "customer_email": "anaya@northstar.demo",
        "status": "Processing",
        "item_summary": "Travel backpack"
    },
    {
        "order_id": "O-702",
        "customer_email": "ravi@northstar.demo",
        "status": "Dispatched",
        "item_summary": "Desk lamp"
    },
    {
        "order_id": "O-703",
        "customer_email": "anaya@northstar.demo",
        "status": "Delivered",
        "item_summary": "Coffee mug"
    },
    {
        "order_id": "O-704",
        "customer_email": "ravi@northstar.demo",
        "status": "Processing",
        "item_summary": "Laptop sleeve"
    }
]


def seed_orders():
    print("SupportPilot AI - Demo Order Setup")
    print("----------------------------------")

    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            for order in DEMO_ORDERS:

                cursor.execute(
                    """
                    SELECT id
                    FROM users
                    WHERE email = %s
                      AND role = 'customer';
                    """,
                    (order["customer_email"],)
                )

                customer = cursor.fetchone()

                if not customer:
                    raise ValueError(
                        f"Customer not found: {order['customer_email']}"
                    )

                customer_id = customer[0]

                cursor.execute(
                    """
                    INSERT INTO orders (
                        order_id,
                        customer_id,
                        status,
                        item_summary
                    )
                    VALUES (%s, %s, %s, %s)
                    ON CONFLICT (order_id) DO NOTHING
                    RETURNING order_id;
                    """,
                    (
                        order["order_id"],
                        customer_id,
                        order["status"],
                        order["item_summary"]
                    )
                )

                result = cursor.fetchone()

                if result:
                    print(f"Created order: {result[0]}")
                else:
                    print(f"Already exists: {order['order_id']}")

    print("\nDemo order setup completed.")


if __name__ == "__main__":
    seed_orders()
