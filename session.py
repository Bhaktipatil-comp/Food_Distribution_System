from datetime import datetime

class Session:
    username = ""
    order = {}
    order_time = None
    cancel_count = 0
    blocked = False

session = Session()
