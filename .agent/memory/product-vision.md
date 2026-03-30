# Product Vision

**Why it exists**: To eliminate guesswork in industrial energy consumption, allowing precise monitoring of heavy machinery electrical draw to avoid billing surprises.

**What problems it solves**: Lack of real-time visibility into machine-level power usage and delayed maintenance due to undetected motor faults.

**Target audience**: Factory plant managers, auditors, and equipment maintenance engineers.

**How it works**:
Data is ingested from hourly readings into a Kafka topic. A backend stack built on TimescaleDB and FastAPI stores and aggregates this time-series data. The system provides REST endpoints allowing the dashboard to display live gauges, historical trends, and algorithm-based anomaly alerts.

**User Experience Goals**:
- Fast real-time dashboard updates (sub-100ms API response).
- Clear visualizations separating normal consumption trends from critical spikes.
- "Deploy Tomorrow" simplicity – minimal configuration required to spin up the local environment.

**Success Metrics**:
- Successful automated ingestion of the complete test dataset without schema errors.
- Correctly flagging usage spikes as anomalies.
- Reliable dashboard loading of historical trends for multiple meters simultaneously.
