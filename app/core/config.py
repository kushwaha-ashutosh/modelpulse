import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/modelpulse"
    )

    API_KEY: str = os.getenv("API_KEY", "changeme")

    DRIFT_THRESHOLD: float = float(os.getenv("DRIFT_THRESHOLD", 0.2))
    ERROR_RATE_THRESHOLD: float = float(os.getenv("ERROR_RATE_THRESHOLD", 0.05))
    LATENCY_P95_THRESHOLD: float = float(os.getenv("LATENCY_P95_THRESHOLD", 500))

settings = Settings()
