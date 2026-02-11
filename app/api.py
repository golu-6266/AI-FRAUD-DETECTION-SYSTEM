from flask import Blueprint, request, jsonify
from models import db, Transaction
from fraud_service import detect_fraud
import uuid, datetime

api = Blueprint("api", __name__)

@api.route("/api/predict", methods=["POST"])
def predict():
    data = request.json

    risk, status = detect_fraud(
        data["amount"],
        data["old_balance"],
        data["new_balance"],
        data["tx_type"]
    )

    txn = Transaction(
        txn_id=str(uuid.uuid4())[:8],
        amount=data["amount"],
        bank=data["bank"],
        location=data["location"],
        time=datetime.datetime.now().strftime("%d-%m-%Y %H:%M"),
        risk=risk,
        status=status
    )

    db.session.add(txn)
    db.session.commit()

    return jsonify({
        "risk": risk,
        "status": status
    })
