from database import get_connection


def view_employees():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM employees")
        employees = cursor.fetchall()

        if not employees:
            print("No employees found")
            return

        for employee in employees:
            print("=" * 40)
            print(f"ID: {employee[0]}")
            print(f"Name: {employee[1]}")
            print(f"Date hired: {employee[2]}")
            print(f"Email: {employee[3]}")
            print(f"Salary: R{employee[4]:,.2f}")

        print("=" * 40)
        print(f"Total employees: {len(employees)}")

    finally:
        connection.close()