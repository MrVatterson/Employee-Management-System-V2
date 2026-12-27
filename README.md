# Employee Management System V2

A Python-based Employee Management System that uses SQLite to store and manage employee information permanently. The application follows a modular structure to improve code readability, reusability and maintainability.

## Features

- Add new employees.
- Automatically generate unique five-digit employee IDs.
- View all registered employees.
- Search for employees by ID.
- Update employee salaries.
- Update employee email addresses.
- Delete employees with confirmation.
- Prevent duplicate email addresses.
- Input validation and exception handling.
- Permanent database storage.

## Technologies Used

- Python
- SQLite
- Git and GitHub

## Project Structure

| File | Description |
|---|---|
| main.py | Main menu and application entry point |
| database.py | Database connection and table creation |
| add_employee.py | Employee registration and ID generation |
| search_employee.py | Employee search functionality |
| view_employees.py | Displaying employee records |
| update_employee.py | Updating salaries and email addresses |
| delete_employee.py | Employee deletion |
| .gitignore | Excludes unnecessary and private files |

## How to Run

1. Clone or download the repository.
2. Open the project folder in your terminal.
3. Run `python main.py`.

The SQLite database is created automatically when the application starts. No external Python libraries are required.

## Concepts Applied

- CRUD operations
- Relational databases
- SQL constraints
- Parameterised SQL queries
- Exception handling
- Modular programming
- Input validation
- Code reusability

## Development Approach

The application follows a modular programming approach, separating database operations, employee management and user interaction into individual modules. This improves code readability, reusability and maintainability.

The system also implements input validation, database constraints and exception handling to ensure reliable data management.

## Author

Richard Shima Setlale

Computer Science and Mathematics Student