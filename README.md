# TX AI → Energy Impact

A minimal, runnable skeleton for the **AI Load → Price Impact Dashboard for Texas**.

## Quickstart

### 1) Clone / open the folder
This skeleton is self-contained here. If you downloaded a ZIP, extract it and `cd` into:
```bash
cd tx-ai-energy-impact
```

### 2) Create `.env`
```bash
cp .env.example .env
```

### 3) Start Postgres (Docker)
If you have Docker:
```bash
docker compose up -d
```
This launches Postgres on `localhost:5432` with a persistent volume.

### 4) Create a Python venv and install deps
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r ../requirements.txt  # use the requirements we generated earlier
```

### 5) Run the API
```bash
uvicorn src.app.main:app --reload --host 0.0.0.0 --port 8000
```
Open http://127.0.0.1:8000/ and http://127.0.0.1:8000/docs for Swagger.

### 6) Seed the database (optional placeholder)
```bash
python -m src.ingest.ercot_ingest --bootstrap
```

---

## What’s here

- **FastAPI** app with:
  - `/health` (basic check)
  - `/scenarios/preview` (stub: echoes inputs, validates payloads)
- **Async SQLAlchemy** setup with a simple `zones` table
- **Docker Compose** for Postgres
- **Makefile** helpers

You can extend from here by:
- Creating tables for `prices`, `load`, and scenario outputs
- Adding ingestion jobs under `src/ingest/`
- Implementing a regression model pipeline in `src/models/`

---

## Project Structure
```
tx-ai-energy-impact/
├── .env.example
├── docker-compose.yml
├── Makefile
├── README.md
└── src
    ├── app
    │   ├── __init__.py
    │   ├── config.py
    │   ├── database.py
    │   ├── deps.py
    │   ├── main.py
    │   └── routers
    │       ├── __init__.py
    │       ├── health.py
    │       └── scenarios.py
    ├── ingest
    │   ├── __init__.py
    │   └── ercot_ingest.py
    └── models
        ├── __init__.py
        ├── base.py
        └── zone.py
```
