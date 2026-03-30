# Industrial Energy Monitoring System (IEMS)

This repository contains the architecture and scaffolding for the Industrial Energy Monitoring System, completely optimized for a zero-infrastructure local footprint without Docker.

## Architecture & Components
- **Primary Dataset**: `Energy_consumption_dataset_for_Company1.csv`
- **Ingestion Pipeline**: Python worker inserting dataset rows into an embedded SQLite database (`ingestion/ingest.py`).
- **Data Layer**: SQLite file-based database for zero-system-overhead data storage.
- **Backend API**: FastAPI REST endpoints for fetching metrics, aggregations, and anomalies (`backend/main.py`).
- **Frontend Dashboard**: Next.js React application (Needs Node.js to initialize).

## How to Run Locally

### 1. Run the Backend API
Install Python dependencies and run FastAPI natively. When initialized, SQLAlchemy will automatically create the `energy_db.db` SQLite file:
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
View the interactive API docs at `http://localhost:8000/docs`.

### 2. Start Data Ingestion
Stream the CSV dataset directly into the SQLite database:
```bash
cd ingestion
python ingest.py
```

### 3. Initialize the Frontend (Requires Node.js)
Because Node.js (`npx`) might not be detected on your system, you must install it first from nodejs.org. Then initialize the Next.js dashboard:
```bash
npx create-next-app@latest frontend --ts --eslint --no-tailwind --app --src-dir --import-alias "@/*"
cd frontend
npm run dev
```

## System Scalability
Using SQLite removes the need for background docker containers like TimescaleDB, allowing the entire pipeline to run naively on basic Python installs, perfect for testing and single-node "Deploy Tomorrow" architectures.
