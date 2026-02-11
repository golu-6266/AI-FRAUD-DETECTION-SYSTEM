import random
import uuid
import datetime
import requests

def generate_txn_id():
    return str(uuid.uuid4())[:8]

def get_current_time():
    return datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

def get_bank():
    banks = [
        "State Bank of India",
        "HDFC Bank",
        "ICICI Bank",
        "Axis Bank",
        "Punjab National Bank"
    ]
    return random.choice(banks)

def get_location():
    try:
        res = requests.get("https://ipinfo.io/json", timeout=3).json()
        city = res.get("city", "Unknown")
        country = res.get("country", "")
        return f"{city}, {country}"
    except:
        return "Unknown"
