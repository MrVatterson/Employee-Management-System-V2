import random
import sqlite3
import math
from datetime import date
from database import get_connection


def generate_employee_id(cursor):
    cursor.execute("SELECT employee_id FROM employees")
    used_ids = {row[0] for row in cursor.fetchall()}

    available_ids = list(
        set(range(10000, 100000)) - used_ids
    )

    if not available_ids:
        raise ValueError("No employee IDs available")

    return random.choice(available_ids)


def add_employee():
    name = input("Enter employee name: ").strip()
    email = input("Enter email address: ").strip().lower()

    if not name:
        print("Name cannot be empty")
        return

    if email.count("@") != 1 or not all(email.split("@")):
        print("Invalid email address")
        return

    try:
        salary = float(input("Enter salary: ").replace(" ", ""))

        if not math.isfinite(salary) or salary <= 0:
            print("Invalid salary")
            return

    except ValueError:
        print("Enter a valid salary")
        return

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("BEGIN IMMEDIATE")

        employee_id = generate_employee_id(cursor)
        date_hired = date.today().isoformat()

        cursor.execute("""
        INSERT INTO employees
        (employee_id, employee_name, date_hired, email, salary)
        VALUES (?, ?, ?, ?, ?)
        """, (employee_id, name, date_hired, email, salary))

        connection.commit()

        print("Employee added successfully")
        print(f"Employee ID: {employee_id}")

    except sqlite3.IntegrityError:
        connection.rollback()
        print("Employee ID or email already exists")

    except (sqlite3.Error, ValueError) as error:
        connection.rollback()
        print(error)

    finally:
        connection.close()