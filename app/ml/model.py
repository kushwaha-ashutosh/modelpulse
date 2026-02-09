import joblib
import numpy as np

MODEL_PATH = "app/ml/model.joblib"

model = joblib.load(MODEL_PATH)


def predict(features: dict):
    arr = np.array([[v for v in features.values()]])
    pred = model.predict(arr)[0]
    prob = model.predict_proba(arr)[0][1]
    return float(pred), float(prob)
