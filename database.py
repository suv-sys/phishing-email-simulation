
import sqlite3
from pathlib import Path


# Database location
BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "simulation.db"


def initialize_database():

    # Create database folder if it doesn't exist
    DATABASE_DIR.mkdir(exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS interactions (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                email_id INTEGER NOT NULL,

                sender TEXT NOT NULL,

                subject TEXT NOT NULL,

                action TEXT NOT NULL,

                is_phishing INTEGER NOT NULL,

                is_correct INTEGER,

                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

            )
        """)

        connection.commit()

    finally:
        connection.close()


def save_interaction(
    email_id,
    sender,
    subject,
    action,
    is_phishing,
    is_correct
):

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO interactions (
                email_id,
                sender,
                subject,
                action,
                is_phishing,
                is_correct
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            email_id,
            sender,
            subject,
            action,
            int(is_phishing),
            is_correct
        ))

        connection.commit()

    finally:
        connection.close()


def get_all_interactions():

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM interactions
            ORDER BY timestamp DESC, id DESC
        """)

        records = cursor.fetchall()

        return [dict(record) for record in records]

    finally:
        connection.close()


def reset_interactions():
    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        # Delete all previous interaction records
        cursor.execute("DELETE FROM interactions")

        # Reset the record numbering
        cursor.execute(
            "DELETE FROM sqlite_sequence WHERE name='interactions'"
        )

        connection.commit()

    finally:
        connection.close()