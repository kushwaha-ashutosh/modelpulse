from app.monitoring.metrics_processor import compute_metrics
from app.db.session import SessionLocal


def test_compute_metrics_runs():
    db = SessionLocal()
    try:
        compute_metrics(db)
    finally:
        db.close()
