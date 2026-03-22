from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton
from session import session

MEALS = {
    "Gujarati": ["Dal Dhokli", "Khichdi", "Undhiyo"],
    "Maharashtrian": ["Dal Bhaat", "Potato Bhaji", "Kanda Bhaji"],
    "Punjabi": ["Rajma", "Chole", "Paneer"],
    "South Indian": ["Idli", "Dosa", "Sambar"],
    "Chinese": ["Noodles", "Fried Rice", "Manchurian"],
    "Bengali": ["Rice Curry", "Fish Curry", "Dal"]
}

class MealPage(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

    def showEvent(self, e):
        while self.layout.count():
            self.layout.takeAt(0).widget().deleteLater()

        for m in MEALS[session.order["cuisine"]] + ["Chapati"]:
            btn = QPushButton(m)
            btn.clicked.connect(lambda _, x=m: self.select(x))
            self.layout.addWidget(btn)

    def select(self, meal):
        session.order["meal"] = meal
        self.stack.setCurrentIndex(4)
