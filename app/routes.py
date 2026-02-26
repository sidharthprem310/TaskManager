from flask import Blueprint, request, jsonify
from .database import db
from .models import Task, User

api = Blueprint("api", __name__)

@api.route("/", methods=["GET"])
def api_index():
    return jsonify({
        "message": "TaskManager API endpoints",
        "endpoints": [
            "POST /api/users",
            "GET /api/tasks",
            "POST /api/tasks",
            "PUT /api/tasks/<id>",
            "DELETE /api/tasks/<id>"
        ]
    })

# -------------------------------
# Create User
# -------------------------------
@api.route("/users", methods=["POST"])
def create_user():
    data = request.json

    if not data.get("username") or not data.get("email"):
        return jsonify({"error": "Username and Email required"}), 400

    user = User(
        username=data["username"],
        email=data["email"]
    )

    try:
        db.session.add(user)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Username or email already exists"}), 400

    return jsonify({"message": "User created", "user_id": user.id}), 201


# -------------------------------
# Create Task
# -------------------------------
@api.route("/tasks", methods=["POST"])
def create_task():
    data = request.json

    if not data.get("user_id") or not data.get("title"):
        return jsonify({"error": "user_id and title required"}), 400

    task = Task(
        user_id=data["user_id"],
        title=data["title"],
        description=data.get("description"),
        status=data.get("status", "pending")
    )

    try:
        db.session.add(task)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Failed to create task, invalid user_id or database error"}), 400

    return jsonify({"message": "Task created", "task_id": task.id}), 201


# -------------------------------
# Get Tasks with Pagination + Filters
# -------------------------------
@api.route("/tasks", methods=["GET"])
def get_tasks():
    user_id = request.args.get("user_id")
    status = request.args.get("status")

    page = int(request.args.get("page", 1))
    per_page = int(request.args.get("per_page", 10))

    query = Task.query

    if user_id:
        query = query.filter(Task.user_id == user_id)

    if status:
        query = query.filter(Task.status == status)

    query = query.order_by(Task.created_at.desc())

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)

    tasks = [
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "created_at": task.created_at,
        }
        for task in pagination.items
    ]

    return jsonify({
        "total": pagination.total,
        "page": page,
        "per_page": per_page,
        "tasks": tasks
    })


# -------------------------------
# Update Task Status
# -------------------------------
@api.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.json

    task.status = data.get("status", task.status)
    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)

    db.session.commit()

    return jsonify({"message": "Task updated"})


# -------------------------------
# Delete Task
# -------------------------------
@api.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)

    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Task deleted"})