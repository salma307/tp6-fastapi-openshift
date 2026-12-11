from fastapi import FastAPI

from app.config import APP_NAME, ENVIRONMENT

app = FastAPI(title=APP_NAME)


@app.get("/")
def root():
    return {"message": "the server is now active"}


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/medicine")
def medicine():
    return {
        "author": "Salma Hafid",
        "environment": ENVIRONMENT,
        "medicines": [
            {"id": 1, "name": "Paracetamol", "dosage": "500 mg"},
            {"id": 2, "name": "Ibuprofen", "dosage": "400 mg"},
            {"id": 3, "name": "Amoxicillin", "dosage": "1 g"},
        ],
    }
