# Flask Task Manager API

A professional, robust, and scalable RESTful API built with Flask for managing tasks. This API features JWT authentication, pagination, filtering, sorting, centralized error handling, and comprehensive unit tests.

## 🚀 Features
- **User Authentication:** Secure user signup and login using JWT (`Flask-JWT-Extended`) and password hashing (`Flask-Bcrypt`).
- **Task Management:** Full CRUD operations (Create, Read, Update, Delete) for tasks.
- **Advanced Querying:** Support for filtering by completion status, pagination, and sorting by priority, due date, or creation time.
- **Centralized Error Handling:** Standardized JSON responses for all success and error scenarios.
- **Service Layer Architecture:** Clean separation of concerns using controllers and services.
- **Database Migrations:** Ready for schema changes using `Flask-Migrate`.
- **Automated Testing:** Comprehensive unit tests built with `pytest`.

## 🛠 Tech Stack
- **Framework:** Python, Flask
- **Database:** SQLite (default), SQLAlchemy ORM
- **Authentication:** Flask-JWT-Extended, Flask-Bcrypt
- **Migrations:** Flask-Migrate
- **Testing:** pytest

## ⚙️ Installation & Setup

1. **Navigate to the project directory:**
   ```bash
   cd d:\projects\task-manager-api
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - **Windows:** `.\venv\Scripts\activate`
   - **macOS/Linux:** `source venv/bin/activate`

4. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Initialize the database:**
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

6. **Run the application:**
   ```bash
   python run.py
   ```
   The API will be available at `http://127.0.0.1:5000/`.

## 🧪 Running Tests
To run the complete test suite:
```bash
pytest
```
To run tests with extra detail (verbose mode), use `pytest -v`.

## 🔒 Authentication Guide

All Task endpoints require an active JWT token. To access them:
1. **Signup** to create a user account.
2. **Login** with your credentials to receive an `access_token`.
3. Pass the token in the `Authorization` header of your subsequent requests:
   ```text
   Authorization: Bearer <your_access_token>
   ```

## 📚 API Endpoints

### 1. Authentication Endpoints

#### Signup
- **URL:** `POST /api/auth/signup`
- **Body:**
  ```json
  {
    "username": "johndoe",
    "email": "johndoe@example.com",
    "password": "securepassword123"
  }
  ```

#### Login
- **URL:** `POST /api/auth/login`
- **Body:**
  ```json
  {
    "email": "johndoe@example.com",
    "password": "securepassword123"
  }
  ```

### 2. Task Endpoints (JWT Required)

#### Create a Task
- **URL:** `POST /api/tasks/`
- **Body:**
  ```json
  {
    "title": "Complete documentation",
    "description": "Write a professional README file.",
    "priority": "high",
    "due_date": "2026-06-01T10:00:00Z"
  }
  ```

#### Get All Tasks
- **URL:** `GET /api/tasks/`
- **Query Parameters:**
  - `page` (default: 1): Page number
  - `per_page` (default: 10): Items per page
  - `completed` (optional): `true` or `false`
  - `sort_by` (default: `created_at`): Options include `due_date`, `priority`
  - `sort_order` (default: `desc`): `asc` or `desc`

#### Get Single Task
- **URL:** `GET /api/tasks/<task_id>`

#### Update Task
- **URL:** `PUT /api/tasks/<task_id>`
- **Body (Partial updates allowed):**
  ```json
  {
    "title": "Updated documentation title",
    "completed": true
  }
  ```

#### Delete Task
- **URL:** `DELETE /api/tasks/<task_id>`

#### Mark Task as Complete (Quick Action)
- **URL:** `PATCH /api/tasks/<task_id>/complete`

## 💬 Response Structure Example

All endpoints use a unified, professional response structure.

**Success Response Example:**
```json
{
  "success": true,
  "message": "Task retrieved successfully",
  "data": {
    "id": "uuid-here",
    "title": "Complete documentation",
    "priority": "high",
    "completed": false,
    "user_id": "user-uuid"
  }
}
```

**Error Response Example:**
```json
{
  "success": false,
  "error": {
    "code": 404,
    "message": "Task not found"
  }
}
```
