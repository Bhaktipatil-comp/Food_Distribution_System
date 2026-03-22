import json, os, re
from datetime import datetime, timedelta

FILE = "orders.json"

def load_orders():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

def save_orders(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def valid_mobile(m):
    return m.isdigit() and len(m) == 10

def can_cancel(time):
    return datetime.now() <= time + timedelta(minutes=5)
