from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import time

DATABASE_URL = "postgresql://postgres:postgres@postgres:5432/customers_db"

engine = None

# Retry logic
for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        engine.connect()
        print("✅ Connected to DB")
        break
    except Exception as e:
        print("⏳ Waiting for DB...")
        time.sleep(3)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)