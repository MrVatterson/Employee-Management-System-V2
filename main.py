import sqlite3
from database import create_table
from add_employee import add_employee
from delete_employee import delete_employee
from update_employee import update_salary, update_email
from search_employee import search_employee
from view_employees import view_employees


def main():
    create_table()

    while True:
        print("\n" + "=" * 40)
        print("     EMPLOYEE MANAGEMENT SYSTEM")
        print("=" * 40)
        print("1. Add Employee")
        print("2. Delete Employee")
        print("3. Update Employee Salary")
        print("4. Update Employee Email")
        print("5. View All Employees")
        print("6. Search Employee")
        print("7. Exit")
        print("=" * 40)

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_employee()

            elif choice == "2":
                delete_employee()

            elif choice == "3":
                update_salary()

            elif choice == "4":
                update_email()

            elif choice == "5":
                view_employees()

            elif choice == "6":
                search_employee()

            elif choice == "7":
                print("Thank you for using the system")
                break

            else:
                print("Invalid choice")

        except sqlite3.Error as error:
            print(f"Database error: {error}")


if __name__ == "__main__":
    main()