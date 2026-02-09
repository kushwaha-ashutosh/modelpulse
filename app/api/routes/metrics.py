from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import AggregatedMetrics

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/metrics/latest")
def latest_metrics(db: Session = Depends(get_db)):
    record = db.query(AggregatedMetrics).order_by(
        AggregatedMetrics.timestamp.desc()
    ).first()

    if not record:
        return {}

    return {
        "avg_latency": record.avg_latency,
        "p95_latency": record.p95_latency,
        "error_rate": record.error_rate
    }
