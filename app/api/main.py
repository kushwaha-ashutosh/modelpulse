from fastapi import FastAPI
from app.api.routes import predict, metrics, alerts

app = FastAPI(title="ModelPulse")

app.include_router(predict.router)
app.include_router(metrics.router)
app.include_router(alerts.router)
