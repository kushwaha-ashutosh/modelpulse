from app.monitoring.drift_detector import compute_drift
from app.db.session import SessionLocal


def test_compute_drift_runs():
    db = SessionLocal()
    try:
        compute_drift(db)
    finally:
        db.close()
