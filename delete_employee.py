from database import get_connection
from search_employee import find_employee


def delete_employee():
    try:
        employee_id = int(input("Enter employee ID: "))
    except ValueError:
        print("Invalid employee ID")
        return

    employee = find_employee(employee_id)

    if employee is None:
        print("Employee not found")
        return

    print(f"Employee found: {employee[1]}")

    confirm = input("Confirm deletion (yes/no): ").strip().lower()

    if confirm != "yes":
        print("Deletion cancelled")
        return

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        DELETE FROM employees
        WHERE employee_id = ?
        """, (employee_id,))

        if cursor.rowcount == 0:
            print("Employee not found")
        else:
            connection.commit()
            print("Employee deleted successfully")

    finally:
        connection.close()