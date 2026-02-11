def detect_fraud(amount, old, new, tx):
    risk = 0

    if amount > old:
        risk += 40
    if amount > 100000:
        risk += 25
    if new < 1000:
        risk += 15
    if tx == 1:
        risk += 10

    status = "Fraud" if risk >= 50 else "Genuine"
    return risk, status
