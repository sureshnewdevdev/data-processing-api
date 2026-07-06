# Data Processing API

A FastAPI application for data processing backed by a local SQL Server database,
using SQLAlchemy (via pyodbc) as the ORM and pydantic-settings for configuration.

## Project structure

```
app/
├── main.py           # FastAPI app instance, router registration, table creation
├── config.py         # pydantic-settings: loads DATABASE_URL from .env
├── database.py       # SQLAlchemy engine, session factory, Base, get_db dependency
├── models.py         # SQLAlchemy ORM models
├── schemas.py        # Pydantic v2 request/response schemas
└── routers/
    ├── health.py     # GET /health — runs SELECT 1 against the database
    └── records.py    # Example CRUD endpoints for the DataRecord model
requirements.txt
.env.example
.gitignore
```

## Prerequisites

- Python 3.10+
- A running SQL Server instance reachable from your machine
- The [Microsoft ODBC Driver for SQL Server](https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server)
  (17 or 18) installed. Verify installed drivers with:

  ```bash
  python -c "import pyodbc; print(pyodbc.drivers())"
  ```

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS/Linux
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and fill in your real connection details:

   ```bash
   copy .env.example .env        # Windows
   cp .env.example .env          # macOS/Linux
   ```

   `.env` is git-ignored — never commit real credentials.

4. Run the app:

   ```bash
   uvicorn app.main:app --reload
   ```

5. Open the interactive docs at http://127.0.0.1:8000/docs

## Configuration

All configuration is read from environment variables via `app/config.py`
(`pydantic-settings`), which loads a `.env` file automatically. The only
required variable is:

| Variable       | Description                                             |
|----------------|----------------------------------------------------------|
| `DATABASE_URL` | SQLAlchemy connection string, e.g. `mssql+pyodbc://user:pass@host:1433/dbname?driver=ODBC+Driver+17+for+SQL+Server` |

See `.env.example` for a SQL-login example and a Windows/trusted-authentication example.

## Endpoints

- `GET /health` — runs `SELECT 1` against the database and reports connection status.
- `POST /records/` — create a `DataRecord`.
- `GET /records/` — list `DataRecord`s (supports `skip`/`limit` query params).
- `GET /records/{id}` — fetch a single `DataRecord`.

## Notes

- Tables are created automatically on startup via `Base.metadata.create_all()`
  for convenience in development. For production, replace this with a proper
  migration tool such as [Alembic](https://alembic.sqlalchemy.org/).
