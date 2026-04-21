from database import SessionLocal, engine
from models import Base, Customer
from fastapi import FastAPI
import requests

Base.metadata.create_all(bind=engine)

app = FastAPI()

MOCK_API = "http://mock-server:5000/api/customers"

@app.get("/")
def home():
    return {"message": "Pipeline Service Running"}

@app.post("/api/ingest")
def ingest_data():
    import time

    db = SessionLocal()

    page = 1
    total_processed = 0

    while True:
        # 🔁 Retry logic for mock-server
        for _ in range(5):
            try:
                response = requests.get(f"{MOCK_API}?page={page}&limit=10")
                data = response.json()
                break
            except Exception:
                print("⏳ Waiting for mock-server...")
                time.sleep(2)
        else:
            return {"error": "Mock server not available"}

        customers = data.get("data", [])

        if not customers:
            break

        for c in customers:
            existing = db.query(Customer).filter_by(customer_id=c["customer_id"]).first()

            if existing:
                for key, value in c.items():
                    setattr(existing, key, value)
            else:
                new_customer = Customer(**c)
                db.add(new_customer)

        db.commit()

        total_processed += len(customers)
        page += 1

    return {
        "status": "success",
        "records_processed": total_processed
    }