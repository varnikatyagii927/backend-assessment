from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
import time

DATABASE_URL = os.getenv("DATABASE_URL")

engine = None

# Retry until DB is ready
for i in range(15):
    try:
        engine = create_engine(DATABASE_URL)
        conn = engine.connect()
        conn.close()
        print("✅ Database connected!")
        break
    except Exception as e:
        print(f"⏳ Waiting for database... ({i+1}/15)")
        time.sleep(2)

if engine is None:
    raise Exception("❌ Could not connect to database")

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()