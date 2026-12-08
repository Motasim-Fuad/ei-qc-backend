# EI QC System API

A FastAPI backend for recording garment quality inspections. It uses PostgreSQL for persistence, SQLAlchemy for models, and Pydantic for request and response schemas.

## Inspection areas

- [Fabric inspections](app/routes/fabric.py) under `/api/fabric`
- [Cutting inspections](app/routes/cutting.py) under `/api/cutting`
- [Inline quality checks](app/routes/inline_qc.py) under `/api/inline`
- [Endline quality checks](app/routes/endline_qc.py) under `/api/endline`

## Run locally

Use Python 3.12 and a dedicated local PostgreSQL database. The app creates its tables on startup.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Set `DATABASE_URL` in an untracked local `.env` file. Replace the examples with your local database credentials.

```dotenv
DATABASE_URL=postgresql://local_user:local_password@localhost:5432/ei_qc_dev
```

```sh
python -m uvicorn app.main:app --reload
```

Open Swagger UI at `http://127.0.0.1:8000/docs`. Use a development database with synthetic records for demos.

## Source layout

- [Application entry point](app/main.py) registers the inspection routers.
- [Database configuration](app/database.py) uses `DATABASE_URL`.
- [Models](app/models/) define stored inspection data.
- [Schemas](app/schemas/) define API payloads.
