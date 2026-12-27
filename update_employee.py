import sqlite3
import math
from database import get_connection


def update_salary():
    try:
        employee_id = int(input("Enter employee ID: "))
        salary = float(input("Enter new salary: ").replace(" ", ""))

        if not math.isfinite(salary) or salary <= 0:
            print("Invalid salary")
            return

    except ValueError:
        print("Invalid input")
        return

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        UPDATE employees
        SET salary = ?
        WHERE employee_id = ?
        """, (salary, employee_id))

        if cursor.rowcount == 0:
            print("Employee not found")
        else:
            connection.commit()
            print("Salary updated successfully")

    finally:
        connection.close()


def update_email():
    try:
        employee_id = int(input("Enter employee ID: "))
    except ValueError:
        print("Invalid employee ID")
        return

    email = input("Enter new email: ").strip().lower()

    if email.count("@") != 1 or not all(email.split("@")):
        print("Invalid email address")
        return

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        UPDATE employees
        SET email = ?
        WHERE employee_id = ?
        """, (email, employee_id))

        if cursor.rowcount == 0:
            print("Employee not found")
        else:
            connection.commit()
            print("Email updated successfully")

    except sqlite3.IntegrityError:
        connection.rollback()
        print("Email address already exists")

    finally:
        connection.close()