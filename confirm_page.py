from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox
from datetime import datetime
from session import session
from utils import load_orders, save_orders, can_cancel

class ConfirmPage(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack

        layout = QVBoxLayout()
        self.info = QLabel()
        self.note = QLabel("Cancel allowed only within 5 minutes")

        confirm = QPushButton("Confirm")
        cancel = QPushButton("Cancel")

        confirm.clicked.connect(self.confirm)
        cancel.clicked.connect(self.cancel)

        layout.addWidget(self.info)
        layout.addWidget(self.note)
        layout.addWidget(confirm)
        layout.addWidget(cancel)
        self.setLayout(layout)

    def showEvent(self, e):
        session.order_time = datetime.now()
        self.info.setText(str(session.order))

    def confirm(self):
        orders = load_orders()
        session.order["status"] = "CONFIRMED"
        orders.append(session.order)
        save_orders(orders)
        self.stack.setCurrentIndex(1)

    def cancel(self):
        if not can_cancel(session.order_time):
            QMessageBox.warning(self,"Error","Time expired")
            return

        session.cancel_count += 1
        if session.cancel_count >= 3:
            session.blocked = True

        orders = load_orders()
        session.order["status"] = "CANCELLED"
        orders.append(session.order)
        save_orders(orders)

        QMessageBox.information(self,"Cancelled","Order Cancelled")
        self.stack.setCurrentIndex(1)
