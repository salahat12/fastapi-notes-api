# Notes API

A small REST API for notes, built with FastAPI, SQLAlchemy and PostgreSQL, packaged with Docker and tested with pytest.

**This is a learning project.** I used it to practise Docker, docker-compose, pytest and GitHub Actions on a simple backend. It was written with AI assistance (Claude), and I am going through the code to understand each part. It is not production software: there is no authentication, no migrations and no pagination metadata.

## What it does

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/notes` | Create a note (`title` required, `content` optional) |
| GET | `/notes` | List notes (`skip`, `limit`) |
| GET | `/notes/{id}` | Get one note |
| PATCH | `/notes/{id}` | Update only the fields you send |
| DELETE | `/notes/{id}` | Delete a note |

Interactive docs are at `http://localhost:8000/docs` when the app is running.

## Run with Docker

```bash
docker compose up --build
```

This starts PostgreSQL and the API (port 8000). The API waits for the database health check before starting.

## Run the tests

```bash
pip install -r requirements-dev.txt
pytest -q
```

Tests use a local SQLite file, so they do not need Docker or PostgreSQL. The same tests run on every push through GitHub Actions (`.github/workflows/ci.yml`).

## Project layout

```
app/
  main.py       routes
  models.py     SQLAlchemy model
  schemas.py    request and response models (Pydantic)
  database.py   engine and session, DATABASE_URL from the environment
tests/          pytest tests
Dockerfile
docker-compose.yml
```

## Known limits

- No authentication or user accounts.
- Tables are created at start-up (no Alembic migrations).
- Default PostgreSQL credentials in `docker-compose.yml` are for local use only.
