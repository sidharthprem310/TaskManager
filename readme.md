# Task Management System

A robust and scalable RESTful API for managing users and tasks, built with Flask and MySQL.

## 🚀 Features
- **RESTful API**: Clean and standard endpoints for User and Task management.
- **Optimized Database Queries**: Indexed MySQL queries ensuring fast retrieval.
- **Pagination & Filtering**: Efficiently handle large datasets with built-in pagination and status/user filters.
- **Clean Architecture**: Modular structure separating concerns (routing, models, config).
- **Error Handling**: Graceful error handling for database constraints and missing data.

## 🏗️ Architecture
The application follows a modular, Model-Route (Controller) architecture designed for scalability and maintainability:
- **Application Factory**: Uses the application factory pattern (`app/__init__.py`) to create and configure the Flask app instances dynamically.
- **Blueprints**: API routes are encapsulated within a Flask Blueprint (`app/routes.py`) for clean URL namespace management (`/api`).
- **ORM Layer**: Uses **SQLAlchemy** (`app/models.py`) to map Python classes to MySQL database tables, abstracting raw SQL queries.
- **Configuration Management**: Environment variables are strictly managed via `python-dotenv` and loaded into a centralized Config object (`app/config.py`).

## ⚙️ System Workflow
1. **Client Request**: A client (e.g., Postman, Frontend Web App) sends an HTTP request (GET, POST, PUT, DELETE) to a specific API endpoint (e.g., `/api/tasks`).
2. **Routing**: Flask's Blueprint routes the request to the corresponding view function in `routes.py`.
3. **Data Parsing & Validation**: The function parses incoming JSON payloads or URL query parameters and validates required fields.
4. **Business Logic & ORM**: The application interacts with the database via SQLAlchemy models to perform CRUD operations (Create, Read, Update, Delete). Catch blocks handle `IntegrityErrors` (like duplicate usernames).
5. **Database Execution**: The PyMySQL driver executes the translated SQL queries against the MySQL database.
6. **JSON Response**: The application formats the results or error messages into JSON and returns them to the client with the appropriate HTTP status code (e.g., `200 OK`, `201 Created`, `400 Bad Request`).

## 🛠️ Technology Stack
- **Backend Framework**: Python 3.x, Flask
- **Database**: MySQL
- **ORM**: Flask-SQLAlchemy
- **Database Migrations**: Flask-Migrate (Alembic)
- **Database Driver**: PyMySQL / MySQLdb
- **Environment Management**: python-dotenv

## ⚙️ Setup Instructions

1. **Clone repository**
   ```bash
   git clone <repository-url>
   cd TaskManager
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
   ```

3. **Install requirements**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**
   Create a `.env` file in the root directory:
   ```env
   DB_USER=root
   DB_PASSWORD=yourpassword
   DB_HOST=localhost
   DB_NAME=task_manager
   SECRET_KEY=supersecretkeyyes
   ```

5. **Setup MySQL**
   Set up your MySQL database and run the provided schema if necessary. Alternatively, the app will auto-create tables on startup or use SQLite as a fallback.
   ```bash
   mysql -u root -p < schema.sql
   ```

6. **Run application**
   ```bash
   python run.py
   ```

## 🌐 Run
The server runs at:
```
http://127.0.0.1:5000/api
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **POST** | `/api/users` | Create a new user (requires `username`, `email`) |
| **POST** | `/api/tasks` | Create a new task (requires `user_id`, `title`) |
| **GET** | `/api/tasks` | Get all tasks (supports `page`, `per_page`, `user_id`, `status` filters) |
| **PUT** | `/api/tasks/<id>` | Update an existing task |
| **DELETE** | `/api/tasks/<id>` | Delete a task |