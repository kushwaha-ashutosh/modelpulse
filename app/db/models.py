import uuid
from sqlalchemy import Column, String, Float, Boolean, DateTime, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.session import Base

class PredictionLog(Base):
    __tablename__ = "prediction_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    features = Column(JSON)
    prediction = Column(Float)
    latency_ms = Column(Float)
    error = Column(Boolean)


class AggregatedMetrics(Base):
    __tablename__ = "aggregated_metrics"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    avg_latency = Column(Float)
    p95_latency = Column(Float)
    error_rate = Column(Float)


class DriftMetrics(Base):
    __tablename__ = "drift_metrics"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    drift_score = Column(Float)


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    alert_type = Column(String)
    severity = Column(String)
    message = Column(String)
