import requests
import random
import time

URL = "http://localhost:8000/predict"

while True:
    features = {
        "f1": random.uniform(-3, 3),
        "f2": random.uniform(-3, 3),
        "f3": random.uniform(-3, 3),
    }

    requests.post(URL, json=features)
    time.sleep(0.1)
