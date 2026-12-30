
from getpass import getpass

from app.db import get_db_connection
from app.security import hash_password


DEMO_USERS = [
    {
        "name": "Anaya Shah",
        "email": "anaya@northstar.demo",
        "role": "customer",
    },
    {
        "name": "Ravi Kumar",
        "email": "ravi@northstar.demo",
        "role": "customer",
    },
    {
        "name": "Arun",
        "email": "arun@northstar.demo",
        "role": "support_team",
    },
    {
        "name": "Meera",
        "email": "meera@northstar.demo",
        "role": "support_lead",
    },
]


def get_secure_password(name):
    while True:
        password = getpass(f"Create password for {name}: ")

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            continue

        confirmation = getpass("Confirm password: ")

        if password != confirmation:
            print("Passwords do not match. Try again.")
            continue

        return password


def seed_users():
    print("SupportPilot AI - Demo User Setup")
    print("----------------------------------")

    with get_db_connection() as connection:
        with connection.cursor() as cursor:

            for user in DEMO_USERS:
                password = get_secure_password(user["name"])
                password_hash = hash_password(password)

                cursor.execute(
                    """
                    INSERT INTO users (name, email, password_hash, role)
                    VALUES (%s, %s, %s, %s)
                    ON CONFLICT (email) DO NOTHING
                    RETURNING id;
                    """,
                    (
                        user["name"],
                        user["email"],
                        password_hash,
                        user["role"],
                    ),
                )

                result = cursor.fetchone()

                if result:
                    print(
                        f"Created: {user['name']} "
                        f"({user['role']}) - ID: {result[0]}"
                    )
                else:
                    print(
                        f"Already exists: {user['email']} "
                        "(existing account unchanged)"
                    )

    print("\nDemo user setup completed.")


if __name__ == "__main__":
    seed_users()
