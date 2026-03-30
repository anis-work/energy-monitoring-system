# Technology Stack

**Languages**: 
- Python 3.9+ 
- TypeScript/JavaScript (Planned)

**Frameworks & Libraries**:
- **Backend API**: FastAPI, Uvicorn, SQLAlchemy
- **Data/ML**: Pandas, Scikit-learn, Confluent-Kafka
- **Frontend**: Next.js, React, TailwindCSS (Planned)

**Databases & Infrastructure**:
- **Database**: SQLite (Built-in file database via SQLAlchemy)
- **Containerization**: None (Zero-infrastructure approach)

**Constraints**:
- Designed specifically to avoid cloud auto-scaling tools and Docker deployments as per user constraints. Must run naively on a single machine.
- Frontend initialization assumes the host environment possesses an active Node.js (`npx`) installation.
