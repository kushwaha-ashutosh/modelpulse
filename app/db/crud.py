from sqlalchemy.orm import Session
from app.db import models


def insert_prediction(
    db: Session,
    features: dict,
    prediction: float,
    latency_ms: float,
    error: bool,
):
    log = models.PredictionLog(
        features=features,
        prediction=prediction,
        latency_ms=latency_ms,
        error=error,
    )
    db.add(log)
    db.commit()


def insert_aggregated_metrics(db: Session, avg_latency, p95_latency, error_rate):
    record = models.AggregatedMetrics(
        avg_latency=avg_latency,
        p95_latency=p95_latency,
        error_rate=error_rate,
    )
    db.add(record)
    db.commit()


def insert_drift_metric(db: Session, drift_score):
    record = models.DriftMetrics(drift_score=drift_score)
    db.add(record)
    db.commit()


def create_alert(db: Session, alert_type, severity, message):
    alert = models.Alert(
        alert_type=alert_type,
        severity=severity,
        message=message,
    )
    db.add(alert)
    db.commit()
