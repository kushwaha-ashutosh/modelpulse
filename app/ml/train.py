import json
import joblib
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
import os

MODEL_PATH = "app/ml/model.joblib"
BASELINE_PATH = "app/ml/baseline_stats.json"


def train_model():
    # Ensure directory exists
    os.makedirs("app/ml", exist_ok=True)

    X, y = make_classification(
        n_samples=5000,
        n_features=3,
        n_informative=3,
        n_redundant=0,
        n_repeated=0,
        random_state=42
    )

    model = LogisticRegression()
    model.fit(X, y)

    joblib.dump(model, MODEL_PATH)

    baseline = {
        "feature_means": X.mean(axis=0).tolist(),
        "feature_stds": X.std(axis=0).tolist(),
        "prediction_mean": float(y.mean())
    }

    with open(BASELINE_PATH, "w") as f:
        json.dump(baseline, f, indent=2)

    print("Model trained and baseline stats saved.")


if __name__ == "__main__":
    train_model()
