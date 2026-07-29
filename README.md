# Task API

A simple RESTful Task Management API built using **FastAPI**. This project demonstrates the fundamental CRUD (Create, Read, Update, Delete) operations using an **in-memory list** as the data store.

This project was developed as part of the **FlyRank Backend Internship – Week 2 Assignment**.

---

## Features

- Create a new task
- Retrieve all tasks
- Retrieve a task by ID
- Update an existing task
- Delete a task
- Input validation
- Proper HTTP status codes
- Interactive API documentation using Swagger UI

---

## Tech Stack

- Python 3.12+
- FastAPI
- Uvicorn
- Pydantic

---

## Project Structure

```
task-api/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── screenshots/
    └── swagger.png
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/<your-github-username>/task-api.git
```

```bash
cd task-api
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### Install dependencies

Using pip

```bash
pip install -r requirements.txt
```

or using uv

```bash
uv sync
```

---

## Run the Application

Using uv

```bash
uv run uvicorn main:app --reload
```

or

```bash
uvicorn main:app --reload
```

The API will start at:

```
http://127.0.0.1:8000
```

---

# API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# API Endpoints

| Method | Endpoint | Description |
|----------|----------------|----------------------------|
| GET | / | API Information |
| GET | /health | Health Check |
| GET | /tasks | Get all tasks |
| GET | /tasks/{id} | Get task by ID |
| POST | /tasks | Create a new task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

---

# Sample Requests

## Get API Information

```bash
curl -i http://localhost:8000/
```

Response

```json
{
    "name": "Task API",
    "version": "1.0",
    "endpoints": [
        "/tasks"
    ]
}
```

---

## Health Check

```bash
curl -i http://localhost:8000/health
```

Response

```json
{
    "status": "ok"
}
```

---

## Get All Tasks

```bash
curl -i http://localhost:8000/tasks
```

---

## Get Task by ID

```bash
curl -i http://localhost:8000/tasks/1
```

---

## Create Task

```bash
curl -i -X POST http://localhost:8000/tasks ^
-H "Content-Type: application/json" ^
-d "{\"title\":\"Buy Milk\"}"
```

---

## Update Task

```bash
curl -i -X PUT http://localhost:8000/tasks/1 ^
-H "Content-Type: application/json" ^
-d "{\"title\":\"Buy Bread\",\"done\":true}"
```

---

## Delete Task

```bash
curl -i -X DELETE http://localhost:8000/tasks/1
```

---

# HTTP Status Codes

| Status Code | Meaning |
|--------------|----------------|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 404 | Not Found |

---

# Validation Rules

- Task title cannot be empty.
- Task title is required while creating a task.
- Invalid task ID returns **404 Not Found**.
- Invalid request body returns **400 Bad Request**.

---

# Swagger UI Screenshot

Add your screenshot here after testing the API.

```
screenshots/swagger.png
```

Example

```markdown
![Swagger UI](screenshots/swagger.png)
```

---

# Testing

The API was tested using:

- Browser
- Swagger UI
- curl

---

# Notes

- This application stores data in memory.
- Restarting the server resets the task list.
- No database is used in this assignment.

---

# Author

**Soham Naik**

Backend Internship Assignment – Week 2

---

# License

This project is created for educational purposes as part of the FlyRank Backend Internship Program.