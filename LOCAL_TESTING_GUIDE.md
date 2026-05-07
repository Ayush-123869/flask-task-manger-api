# Complete Guide: Running & Testing Your Flask Backend

This guide is designed to help you completely understand how your Flask backend operates, how data flows from a client request to the database, and exactly how to test every single endpoint.

---

## Part 1: Running the Server Locally

Before we can test anything, we need to get the server running. We will do this via your terminal.

### 1. Open Your Terminal
Make sure your terminal is opened to your project folder:
```powershell
cd d:\projects\task-manager-api
```

### 2. The Virtual Environment
A virtual environment is like a "sandbox". It keeps all the Python packages installed for this project completely separate from your main computer. 

**Create the sandbox:**
```powershell
python -m venv venv
```
*(This creates a folder named `venv`)*

**Activate the sandbox:**
```powershell
.\venv\Scripts\activate
```
*(You should now see `(venv)` at the start of your terminal prompt. If you close your terminal, you must run this activation command again before starting your server).*

### 3. Install Dependencies
Now that our sandbox is active, we need to install the tools your code uses (Flask, SQLAlchemy, etc).
```powershell
pip install -r requirements.txt
```

### 4. Database Setup (Migrations)
Your code defines the *shape* of the database (Models), but the database doesn't exist yet. We need to tell Flask to generate the SQLite file based on your Python code.

Initialize the migration folder (only run this once ever):
```powershell
flask db init
```
Generate the SQL instructions to create your tables:
```powershell
flask db migrate -m "Initial tables"
```
Apply those instructions to actually build the `.db` file:
```powershell
flask db upgrade
```

### 5. Start the Server!
```powershell
python run.py
```
You should see output saying: `Running on http://127.0.0.1:5000`. Keep this terminal open! If you close it or press `Ctrl+C`, the server stops.

---

## Part 2: How Data Flows Through the System

Imagine a user wants to create a new task. Here is the journey of that data:

1. **The Client (Frontend or Postman)** sends a standard HTTP `POST` request containing a JSON body (the title of the task) to `http://127.0.0.1:5000/api/tasks/`.
2. **The Route (`app/routes/tasks.py`)** receives the request. It checks if the user has a valid JWT token. If valid, it extracts the JSON data and passes it to the Service layer.
3. **The Service (`app/services/task_service.py`)** applies business logic. It checks if the title is blank (validation). If it's valid, it tells SQLAlchemy to format it.
4. **SQLAlchemy (ORM)** translates the Python `Task` object into an actual SQL `INSERT` command.
5. **The Database (`tasks.db`)** executes the SQL and saves the task permanently.
6. The Route then sends a standardized JSON "Success" response back to the client!

---

## Part 3: Testing with API Clients (Postman/Thunder Client/cURL)

An API Client like Postman or Thunder Client allows you to simulate a frontend application.

> **💡 TIP:** To use cURL, you can paste the commands provided below directly into a second terminal window (while your server runs in the first).

### Step A: User Signup
We must create a user first.

**cURL Command:**
```bash
curl -X POST http://127.0.0.1:5000/api/auth/signup \
-H "Content-Type: application/json" \
-d '{"username": "ayush", "email": "ayush@example.com", "password": "mypassword"}'
```

**Postman / Thunder Client:**
1. Method: `POST`
2. URL: `http://127.0.0.1:5000/api/auth/signup`
3. Body -> Raw -> JSON:
```json
{
  "username": "ayush",
  "email": "ayush@example.com",
  "password": "mypassword"
}
```

### Step B: User Login (Getting your JWT)
When you log in, the server gives you a "ticket" (JWT). You must attach this ticket to all future requests.

**cURL Command:**
```bash
curl -X POST http://127.0.0.1:5000/api/auth/login \
-H "Content-Type: application/json" \
-d '{"email": "ayush@example.com", "password": "mypassword"}'
```

Look at the JSON response. You will see a long string of random characters called `access_token`. **Copy this token.**

### Step C: Creating a Task (Protected)
Now we create a task. We must pass the token in the Headers under `Authorization`.

**Postman / Thunder Client:**
1. Method: `POST`
2. URL: `http://127.0.0.1:5000/api/tasks/`
3. Headers tab: 
   - Key: `Authorization`
   - Value: `Bearer PASTE_YOUR_COPIED_TOKEN_HERE` (Make sure to include the word Bearer and a space).
4. Body tab -> Raw -> JSON:
```json
{
  "title": "Learn Flask testing",
  "priority": "high"
}
```

**cURL Command:**
```bash
curl -X POST http://127.0.0.1:5000/api/tasks/ \
-H "Authorization: Bearer YOUR_TOKEN_HERE" \
-H "Content-Type: application/json" \
-d '{"title": "Learn Flask testing", "priority": "high"}'
```
*You will receive a `201 Created` status code and a JSON response of your saved task with a newly generated UUID.*

### Step D: Get Your Tasks
Let's verify it saved. 

**cURL Command:**
```bash
curl -X GET http://127.0.0.1:5000/api/tasks/ \
-H "Authorization: Bearer YOUR_TOKEN_HERE"
```
*You will receive a `200 OK` status with an array of your tasks.*

### Step E: Update a Task
Copy the `id` of the task you just created from the GET request response.

**cURL Command:**
```bash
curl -X PUT http://127.0.0.1:5000/api/tasks/YOUR_TASK_ID_HERE \
-H "Authorization: Bearer YOUR_TOKEN_HERE" \
-H "Content-Type: application/json" \
-d '{"completed": true}'
```

---

## Part 4: Debugging Common Errors

If you run into issues, look at the terminal where your server is running. Flask will print the exact Python error.

**1. "Address already in use" / Port 5000 conflict**
- *Why:* Another program (or another hidden terminal running Flask) is using port 5000.
- *Fix:* Stop the other terminal, or run Flask on a different port: `flask run --port 5001`.

**2. "ModuleNotFoundError: No module named 'flask'"**
- *Why:* You forgot to activate your virtual environment before running `python run.py`.
- *Fix:* Run `.\venv\Scripts\activate` first.

**3. "OperationalError: no such table: user"**
- *Why:* The database file hasn't been created yet.
- *Fix:* Run the `flask db init / migrate / upgrade` commands shown in Part 1.

**4. 401 Unauthorized / "Missing Authorization Header"**
- *Why:* You are trying to test a task route without providing your JWT token.
- *Fix:* Ensure you logged in, copied the `access_token`, and pasted it into the `Authorization` header exactly as `Bearer <token>`.

**5. 400 Bad Request / "Failed to decode JSON object"**
- *Why:* Your Postman/Thunder Client body has a typo (like a missing comma, or using single quotes `'` instead of double quotes `"`).
- *Fix:* Ensure your JSON body is perfectly formatted. JSON requires double quotes.
