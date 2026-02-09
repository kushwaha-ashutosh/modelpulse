from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import Alert

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/alerts")
def get_alerts(db: Session = Depends(get_db)):
    alerts = db.query(Alert).order_by(Alert.timestamp.desc()).limit(10).all()
    return [
        {
            "type": a.alert_type,
            "severity": a.severity,
            "message": a.message,
            "timestamp": a.timestamp
        }
        for a in alerts
    ]
