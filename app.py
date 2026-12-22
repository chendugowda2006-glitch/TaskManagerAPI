
from flask import Flask, request, jsonify
import sqlite3
from functools import wraps

app = Flask(__name__)

DATABASE = "tasks.db"
API_KEY = "codomax-demo-key-123"


# Connect to SQLite database
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT NOT NULL DEFAULT 'Pending'
        )
    """)

    conn.commit()
    conn.close()


# API authentication
def require_api_key(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        key = request.headers.get("X-API-Key")

        if key != API_KEY:
            return jsonify({"error": "Unauthorized access"}), 401

        return function(*args, **kwargs)

    return wrapper


# Check application
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Task Manager API is running"
    })


# Create a task
@app.route("/tasks", methods=["POST"])
@require_api_key
def create_task():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    title = data.get("title")
    description = data.get("description", "")
    status = data.get("status", "Pending")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Valid title is required"}), 400

    if not isinstance(description, str):
        return jsonify({"error": "Description must be text"}), 400

    if status not in ["Pending", "Completed"]:
        return jsonify({"error": "Invalid status"}), 400

    conn = get_db()

    cursor = conn.execute(
        "INSERT INTO tasks (title, description, status) VALUES (?, ?, ?)",
        (title.strip(), description, status)
    )

    conn.commit()
    task_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Task created successfully",
        "task_id": task_id
    }), 201


# Read all tasks
@app.route("/tasks", methods=["GET"])
@require_api_key
def get_tasks():
    conn = get_db()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()

    return jsonify([dict(task) for task in tasks])


# Read one task
@app.route("/tasks/<int:task_id>", methods=["GET"])
@require_api_key
def get_task(task_id):
    conn = get_db()

    task = conn.execute(
        "SELECT * FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()

    conn.close()

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(dict(task))


# Update a task
@app.route("/tasks/<int:task_id>", methods=["PUT"])
@require_api_key
def update_task(task_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    title = data.get("title")
    description = data.get("description", "")
    status = data.get("status", "Pending")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Valid title is required"}), 400

    if not isinstance(description, str):
        return jsonify({"error": "Description must be text"}), 400

    if status not in ["Pending", "Completed"]:
        return jsonify({"error": "Invalid status"}), 400

    conn = get_db()

    cursor = conn.execute(
        """UPDATE tasks
           SET title = ?, description = ?, status = ?
           WHERE id = ?""",
        (title.strip(), description, status, task_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task updated successfully"})


# Delete a task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
@require_api_key
def delete_task(task_id):
    conn = get_db()

    cursor = conn.execute(
        "DELETE FROM tasks WHERE id = ?", (task_id,)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task deleted successfully"})


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
