from app.db.session import SessionLocal
from app.monitoring.metrics_processor import compute_metrics

def main():
    db = SessionLocal()
    try:
        compute_metrics(db)
        print("Metrics computed.")
    finally:
        db.close()

if __name__ == "__main__":
    main()
