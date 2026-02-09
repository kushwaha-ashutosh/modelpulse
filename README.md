# ModelPulse — ML Drift & Performance Monitoring Platform

Production-style system for monitoring machine learning models in real time. Tracks latency, errors, prediction distributions, and data drift, with automated alerts and a live dashboard.

## Why this project exists

Most ML projects stop at:

```
dataset → notebook → model → accuracy → done
```

Real companies care about:
- Model reliability
- Drift over time
- Latency spikes
- Silent prediction failures

ModelPulse simulates a production ML monitoring platform that detects and alerts on these issues.

## Key Features

- Real-time prediction API
- Latency and error tracking
- Prediction logging
- Drift detection vs training baseline
- Alerting on degradation
- Metrics dashboard
- Unit and integration tests
- Dockerized deployment

## Architecture Overview

```
Client → FastAPI Model Service
            │
            ├── Prediction logs
            │
            ▼
        PostgreSQL
            │
            ├── Metrics Processor
            ├── Drift Detector
            │
            ▼
         Alerts + Metrics
            │
            ▼
        Streamlit Dashboard
```


## Tech Stack

| Layer | Technology |
|-------|------------|
| API | FastAPI |
| ML Model | scikit-learn |
| Database | PostgreSQL |
| Monitoring | Custom metrics + drift detection |
| Dashboard | Streamlit |
| Scheduling | APScheduler |
| Containerization | Docker |
| Testing | Pytest |

## System Capabilities

| Capability | Implemented |
|------------|-------------|
| Real-time inference | ✅ |
| Prediction logging | ✅ |
| Latency tracking | ✅ |
| Error tracking | ✅ |
| Drift detection | ✅ |
| Alert generation | ✅ |
| Metrics aggregation | ✅ |
| API endpoints | ✅ |
| Unit tests | ✅ |
| Docker deployment | ✅ |

## Local Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Train model

```bash
python app/ml/train.py
```

### 3. Start database (Docker)

```bash
docker run -p 5432:5432 \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=modelpulse \
  postgres:15
```

### 4. Initialize DB

```bash
python -m scripts.init_db
```

### 5. Start API

```bash
uvicorn app.api.main:app --reload
```

## Simulate Production Traffic

```bash
python scripts/simulate_traffic.py
```

Then compute metrics:

```bash
python -m scripts.run_metrics
```

Check:

```
http://127.0.0.1:8000/metrics/latest
```

## Run Tests

```bash
pytest
```

Expected:

```
4 passed
```

## API Endpoints

### POST `/predict`

**Input:**

```json
{
  "f1": 1.2,
  "f2": -0.4,
  "f3": 0.9
}
```

**Response:**

```json
{
  "prediction": 1,
  "confidence": 0.82,
  "latency_ms": 35
}
```

### GET `/metrics/latest`

**Returns:**

```json
{
  "avg_latency": 8.2,
  "p95_latency": 15.1,
  "error_rate": 0.01
}
```

### GET `/alerts`

Returns recent alerts.

## Design Trade-offs

| Decision | Alternative | Reason |
|----------|-------------|--------|
| PostgreSQL for logs | Kafka + TSDB | Simpler for project scope |
| Scheduled jobs | Streaming pipeline | Easier local setup |
| REST API | gRPC | Simpler debugging |
| Single model | Multi-model platform | Focus on depth |

## Failure Scenarios Handled

- Invalid input → error logged
- Model failure → error rate increases
- Drift spike → alert generated
- Latency spike → alert triggered

## Limitations (Honest)

- Single model only
- Batch-style metrics computation
- No real-time streaming
- Basic drift metric (mean shift)

## Future Improvements

- Kafka-based logging pipeline
- Prometheus metrics
- Real-time drift detection
- Multi-model support
- Automated model rollback
- SLO-based alerting
- Distributed deployment

## License

MIT

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.