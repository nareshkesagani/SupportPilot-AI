from getpass import getpass

from app.db import get_db_connection
from app.security import hash_password


def reset_password():
    email = "ravi@northstar.demo"

    print("SupportPilot AI - Reset Demo Password")
    print("-------------------------------------")

    password = getpass("Enter a new password (minimum 8 characters): ")

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return

    confirmation = getpass("Confirm new password: ")

    if password != confirmation:
        print("Passwords do not match.")
        return

    hashed_password = hash_password(password)

    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE users
                SET password_hash = %s
                WHERE email = %s
                RETURNING id;
                """,
                (hashed_password, email)
            )

            result = cursor.fetchone()

    if result:
        print("Ravi's password was updated successfully.")
    else:
        print("Account not found. No password was changed.")


if __name__ == "__main__":
    reset_password()