import numpy as np
from sqlalchemy.orm import Session
from app.db.models import PredictionLog
from app.db.crud import insert_aggregated_metrics


def compute_metrics(db: Session):
    logs = db.query(PredictionLog).all()
    if not logs:
        return

    latencies = [l.latency_ms for l in logs]
    errors = [l.error for l in logs]

    avg_latency = float(np.mean(latencies))
    p95_latency = float(np.percentile(latencies, 95))
    error_rate = float(sum(errors) / len(errors))

    insert_aggregated_metrics(db, avg_latency, p95_latency, error_rate)
