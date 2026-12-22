
# Task Manager REST API

## 1. Project Description

Task Manager REST API is a Python-based application
developed using Flask and SQLite.

It helps users create, view, update and delete tasks.

## 2. Technologies Used

- Python
- Flask
- SQLite
- REST API
- JSON
- Visual Studio Code

## 3. Project Features

1. Create new tasks.
2. View all tasks.
3. View a particular task.
4. Update existing tasks.
5. Delete tasks.
6. API key authentication.
7. Input validation.
8. Database storage.

## 4. CRUD Operations

- Create - Add a new task.
- Read - View task details.
- Update - Modify task details.
- Delete - Remove a task.

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /tasks | Create task |
| GET | /tasks | View all tasks |
| GET | /tasks/1 | View one task |
| PUT | /tasks/1 | Update task |
| DELETE | /tasks/1 | Delete task |

## 6. Database

SQLite is used to store task information.

The database table contains:
- ID
- Title
- Description
- Status

## 7. Authentication

The application uses API key authentication
to protect task-related endpoints.

The API key must be provided in the
X-API-Key request header.

## 8. How to Run the Project

1. Install Python.
2. Install Flask.
3. Activate the virtual environment.
4. Run python app.py.
5. Open http://127.0.0.1:5000.

## 9. Conclusion

This project helped me understand Python
application development, Flask, REST APIs,
SQLite database integration, CRUD operations
and API authentication.

## Author

Chendu
