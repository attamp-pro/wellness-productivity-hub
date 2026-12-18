# Wellness & Productivity Hub

A college DBMS project that explores how a relational database and a Flask web application can bring task tracking, mood logging, and learning progress together in one dashboard.

## Features implemented in the prototype

- Task creation, listing, status updates, and deletion
- Mood logs with dates, ratings, and notes
- Learning progress records
- Dashboard summary API endpoints
- Relational schema with user-to-task, user-to-mood, and user-to-learning relationships
- JSON API routes and server-rendered HTML templates

The prototype is intended for local demonstration and learning. Some task and reporting routes still need integration fixes; see **Project status** below.

## Technology stack

| Layer | Technology |
| --- | --- |
| Backend | Python, Flask |
| Database | SQLite, SQL |
| Frontend | HTML, CSS, JavaScript, Jinja templates |
| Database design | Relational tables, primary and foreign keys |

## Architecture

```text
Browser (HTML/CSS/JavaScript)
            |
      Flask routes (app.py)
            |
      CRUD layer (crud.py)
            |
     SQLite (wellness.db)
```

## Repository structure

| File or directory | Responsibility |
| --- | --- |
| `app.py` | Flask routes, JSON responses, dashboard and page rendering |
| `crud.py` | Database connection and CRUD operations |
| `models.sql` | Database schema |
| `db_setup.py` | Creates the local database |
| `sample_data.py` | Inserts demonstration records |
| `report_queries.sql` | Example report queries |
| `ER_diagram.txt` | Database relationship design |
| `templates/` | Dashboard, task, mood and learning pages |
| `static/` | Stylesheets and JavaScript |

## Run locally

Prerequisites: Python 3, pip and Git.

```bash
git clone https://github.com/attamp-pro/wellness-productivity-hub.git
cd wellness-productivity-hub
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: ` .\.venv\Scripts\Activate.ps1`
- Linux/macOS: `source .venv/bin/activate`

Install dependencies and initialize a fresh demonstration database:

```bash
python -m pip install -r requirements.txt
python db_setup.py
python sample_data.py
python app.py
```

Open http://127.0.0.1:5000/. The database setup and sample commands are meant for a fresh database; rerunning them against an existing database may fail.

## API examples

| Method | Route | Purpose |
| --- | --- | --- |
| POST | `/add_user` | Create a user record |
| POST | `/add_task` | Add a task |
| GET | `/users/<user_id>/tasks` | List a user's tasks |
| PUT | `/update_task/<id>` | Update task status |
| DELETE | `/tasks/<task_id>` | Delete a task |
| POST | `/log_mood` | Record mood |
| POST | `/log_learning` | Record learning progress |
| GET | `/report/<user_id>` | Retrieve report data |

## Project status

An educational prototype, not a production service. The current frontend, Flask routes and schema require further integration testing and alignment. Authentication, password handling, authorization, input validation, and safe rendering need hardening before any deployment. Use only fictional sample data and keep the development server local.

## Learning outcomes

Relational database design, parameterized SQL queries, REST-style routing, backend/frontend integration and debugging across application layers.

Developed as a college database-management systems project.
