# Architecture Overview

**System Architecture**: Single-node containerized streaming pipeline.
1. **Source**: CSV dataset representing industrial sensors.
2. **Ingestion Layer**: Python worker inserting dataset rows directly into TimescaleDB (`ingestion/ingest.py`).
3. **Data Layer**: SQLite file acting as a transparent database layer.
4. **API Layer**: FastAPI application serving data via REST endpoints.
5. **Frontend Layer**: Next.js React Dashboard (Pending Node.js).

**Key Components & Paths**:
- `energy_db.db` (Local SQLite database)
- `ingestion/ingest.py` (Data producer)
- `backend/database.py` (SQLAlchemy ORM setup)
- `backend/main.py` (FastAPI Routes)

**Design Patterns**:
- **Direct DB Ingestion**: Python data pump pushing chunked dataframe entries via ORM.
- **Repository Pattern**: FastAPI routes segregating DB transaction dependencies via `get_db()`.

**Data Flow**:
`CSV -> ingest.py -> SQLite -> FastAPI -> Dashboard`
