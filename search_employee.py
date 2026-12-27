from database import get_connection


def find_employee(employee_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        SELECT * FROM employees
        WHERE employee_id = ?
        """, (employee_id,))

        return cursor.fetchone()

    finally:
        connection.close()


def search_employee():
    try:
        employee_id = int(input("Enter employee ID: "))
    except ValueError:
        print("Invalid employee ID")
        return

    employee = find_employee(employee_id)

    if employee is None:
        print("Employee not found")
    else:
        print(f"ID: {employee[0]}")
        print(f"Name: {employee[1]}")
        print(f"Date hired: {employee[2]}")
        print(f"Email: {employee[3]}")
        print(f"Salary: R{employee[4]:,.2f}")