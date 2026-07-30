# Task API with SQLite

A RESTful Task Management API built using **FastAPI** and **SQLite**.

This project is an extension of the Week 2 CRUD API assignment. Instead of storing tasks in memory, it stores them in a SQLite database, allowing data to persist even after restarting the application.

---

## Features

- Create, Read, Update and Delete (CRUD) operations
- SQLite database for persistent storage
- Automatic database and table creation
- Automatic seeding of three sample tasks
- Input validation
- Swagger UI documentation
- Proper HTTP status codes

---

## Tech Stack

- Python 3.12+
- FastAPI
- SQLite (sqlite3)
- Uvicorn
- Pydantic

---

## Why SQLite?

SQLite was chosen because:

- It is a lightweight, serverless database.
- It stores all data in a single file (`tasks.db`).
- No additional database server needs to be installed.
- Data persists after restarting the application.

---

## Project Structure

```text
assignment1_crud_API/
│
├── main.py
├── database.py
├── tasks.db        # created automatically
├── README.md
├── requirements.txt
├── .gitignore
└── screenshots/
    ├── swagger.png
    └── db-browser.png
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-github-username>/backend_assignment1.git
```

Go to the project folder:

```bash
cd backend_assignment1
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it (Windows):

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

or

```bash
uv sync
```

---

## Run the Application

```bash
uv run uvicorn main:app --reload
```

The application will automatically:

- Create `tasks.db` if it does not exist.
- Create the `tasks` table if it does not exist.
- Insert three sample tasks only when the table is empty.

Open:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API Information |
| GET | /health | Health Check |
| GET | /tasks | Get all tasks |
| GET | /tasks/{id} | Get task by ID |
| POST | /tasks | Create a task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

---

## Example SQL Query

The following query lists all tasks stored in the database:

```sql
SELECT * FROM tasks;
```

Example result:

| id | title | done |
|----|----------------------|------|
| 1 | Learn FastAPI | 0 |
| 2 | Complete Assignment | 0 |
| 3 | Push to GitHub | 1 |

---

## Database Location

The SQLite database is stored in:

```text
tasks.db
```

It is created automatically when the application starts.

---

## Screenshots

### Swagger UI

![Swagger UI](screenshots/swagger.png)

### SQLite Database

![DB Browser](screenshots/db-browser.png)

---

## Notes

- Data is stored in SQLite instead of memory.
- Tasks remain available after restarting the application.
- The database is created automatically on first run.

---

## Author

Soham Naik

FlyRank Backend Internship – Week 3 Assignment