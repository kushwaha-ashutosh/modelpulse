from sqlalchemy.orm import Session
from app.core.config import settings
from app.db.crud import create_alert


def check_alerts(db: Session, drift_score, error_rate, p95_latency):
    if drift_score and drift_score > settings.DRIFT_THRESHOLD:
        create_alert(
            db,
            "drift",
            "high",
            f"Drift score exceeded: {drift_score}"
        )

    if error_rate and error_rate > settings.ERROR_RATE_THRESHOLD:
        create_alert(
            db,
            "error_rate",
            "medium",
            f"Error rate high: {error_rate}"
        )

    if p95_latency and p95_latency > settings.LATENCY_P95_THRESHOLD:
        create_alert(
            db,
            "latency",
            "medium",
            f"Latency high: {p95_latency}"
        )
