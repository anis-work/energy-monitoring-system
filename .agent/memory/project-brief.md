# Project Brief: Industrial Energy Monitoring System (IEMS)

**Purpose**: An application serving as an industrial smart meter for electric motors in factories and power plants. It tracks motor power consumption, logs data in real-time, and provides predictive analytics and anomaly detection.

**Core Requirements**:
- Real-time energy monitoring from motor sensors (simulated via CSV ingestion).
- Predictive analytics to forecast monthly demand.
- Anomaly detection to identify faulty motors early.
- Secure API endpoints for plant managers and electricity board reporting.
- 100% native local deployment avoiding all containerization/infrastructure overhead to ensure immediate run-ability.

**Key Stakeholders**:
- Plant Managers (monitoring and alerts)
- Electricity Board (billing and demand forecasting)
- Internal Maintenance Teams (anomaly resolution)

**Project Scope Boundaries**:
Currently scoped to completely native local deployments encompassing ingestion, an embedded SQLite database, machine learning APIs, and a dashboard. Excludes external heavy scaling measures or Docker entirely.
