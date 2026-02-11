from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    txn_id = db.Column(db.String(20))
    amount = db.Column(db.Float)
    bank = db.Column(db.String(50))
    location = db.Column(db.String(50))
    time = db.Column(db.String(30))
    risk = db.Column(db.Integer)
    status = db.Column(db.String(20))
