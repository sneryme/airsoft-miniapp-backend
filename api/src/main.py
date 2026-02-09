from fastapi import FastAPI
import os

app = FastAPI(title="Airsoft Booking API")

@app.get("/health")
def health():
    return {
        "status": "ok",
        "database_url": os.getenv("DATABASE_URL"),
        "redis_url": os.getenv("REDIS_URL"),
    }
