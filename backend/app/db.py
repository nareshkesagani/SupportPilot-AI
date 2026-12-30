
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# Locate the .env file inside the backend folder
ENV_FILE = Path(__file__).resolve().parents[1] / ".env"

load_dotenv(ENV_FILE)


def get_db_connection():
    """
    Create and return a connection to the Neon PostgreSQL database.
    """
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError(
            "DATABASE_URL is missing. Please check backend/.env"
        )

    connection = psycopg.connect(database_url)

    return connection
