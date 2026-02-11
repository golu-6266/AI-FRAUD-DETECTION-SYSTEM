from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid
import datetime
import random

app = FastAPI(
    title="AI Fraud Detection System",
    version="2.0"
)

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- In-memory storage ----------------
transactions = []

# ---------------- Data Model ----------------
class Transaction(BaseModel):
    customer_name: str
    amount: float

# ---------------- Root ----------------
@app.get("/")
def root():
    return {"status": "AI Fraud Detection API running successfully"}

# ---------------- Predict ----------------
@app.post("/predict")
def predict_fraud(txn: Transaction):

    risk_score = 0

    if txn.amount > 50000:
        risk_score += 40
    if txn.amount > 100000:
        risk_score += 30

    fraud = risk_score >= 50
    fraud_probability = risk_score / 100

    record = {
        "transaction_id": str(uuid.uuid4())[:8],
        "customer_name": txn.customer_name,
        "amount": txn.amount,
        "fraud": fraud,
        "risk_score": risk_score,
        "fraud_probability": fraud_probability,
        "risk_level": "HIGH" if fraud else "LOW",
        "time": str(datetime.datetime.now())
    }

    transactions.append(record)

    return record

# ---------------- Transaction History ----------------
@app.get("/transactions")
def get_transactions():
    return transactions
