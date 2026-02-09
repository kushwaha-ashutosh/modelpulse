import json
import numpy as np
from sqlalchemy.orm import Session
from app.db.models import PredictionLog
from app.db.crud import insert_drift_metric

BASELINE_PATH = "app/ml/baseline_stats.json"


def compute_drift(db: Session):
    logs = db.query(PredictionLog).all()
    if not logs:
        return

    with open(BASELINE_PATH) as f:
        baseline = json.load(f)

    baseline_means = np.array(baseline["feature_means"])

    features = np.array([
        list(log.features.values()) for log in logs
    ])

    live_means = features.mean(axis=0)

    drift_score = float(np.linalg.norm(live_means - baseline_means))

    insert_drift_metric(db, drift_score)

    return drift_score
