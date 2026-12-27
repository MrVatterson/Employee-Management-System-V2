import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "employees.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():
    connection = get_connection()

    try:
        connection.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY
                CHECK(employee_id BETWEEN 10000 AND 99999),
            employee_name TEXT NOT NULL,
            date_hired TEXT NOT NULL,
            email TEXT NOT NULL COLLATE NOCASE UNIQUE,
            salary REAL NOT NULL CHECK(salary > 0)
        )
        """)

        connection.commit()

    finally:
        connection.close()