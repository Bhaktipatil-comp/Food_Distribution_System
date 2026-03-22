from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from datetime import datetime, timedelta
from session import Session

class ConfirmPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Confirm Order")
        self.setFixedSize(500, 400)
        self.setStyleSheet("background:#ffffff;")

        Session.order["time"] = datetime.now()
        self.init_ui()

    def init_ui(self):
        summary = QTextEdit()
        summary.setReadOnly(True)

        order = Session.order
        summary.setText(
            f"Meal Type: {order['meal_type']}\n"
            f"Cuisine: {order['cuisine']}\n"
            f"Dish: {order['dish']}\n"
            f"Quantity: {order['qty']}\n"
            f"Location: {order['location']}\n"
            f"Mobile: {order['mobile']}\n"
        )

        confirm_btn = QPushButton("✅ Confirm Order")
        cancel_btn = QPushButton("❌ Cancel Order")

        confirm_btn.clicked.connect(self.confirm_order)
        cancel_btn.clicked.connect(self.cancel_order)

        note = QLabel(
            "⚠ You can cancel the order only within 5 minutes."
        )
        note.setStyleSheet("color:red;font-size:12px;")

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Order Summary"))
        layout.addWidget(summary)
        layout.addWidget(confirm_btn)
        layout.addWidget(cancel_btn)
        layout.addWidget(note)

        self.setLayout(layout)

    def confirm_order(self):
        Session.order["status"] = "CONFIRMED"
        QMessageBox.information(self, "Success", "Order Confirmed")
        self.close()

    def cancel_order(self):
        now = datetime.now()
        order_time = Session.order["time"]

        if now - order_time <= timedelta(minutes=5):
            Session.order["status"] = "CANCELLED"
            Session.cancel_count += 1

            QMessageBox.information(
                self, "Cancelled",
                "Order cancelled successfully"
            )

            if Session.cancel_count >= 3:
                QMessageBox.critical(
                    self, "Blocked",
                    "You are blocked due to repeated cancellations"
                )
            self.close()
        else:
            QMessageBox.warning(
                self, "Error",
                "Cancellation time expired"
            )
