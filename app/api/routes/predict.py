import time
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.crud import insert_prediction
from app.ml.model import predict as model_predict

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/predict")
def predict(features: dict, db: Session = Depends(get_db)):
    start = time.time()
    try:
        pred, prob = model_predict(features)
        error = False
    except Exception:
        pred, prob = None, None
        error = True

    latency = (time.time() - start) * 1000

    insert_prediction(db, features, pred or 0, latency, error)

    if error:
        raise HTTPException(status_code=500, detail="Prediction error")

    return {
        "prediction": pred,
        "confidence": prob,
        "latency_ms": latency
    }
