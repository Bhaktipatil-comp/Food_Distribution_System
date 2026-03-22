from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from session import session


class CuisinePage(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack

        layout = QVBoxLayout()

        title = QLabel("Select Cuisine")
        title.setStyleSheet("font-size:18px; font-weight:bold;")

        layout.addWidget(title)

        cuisines = [
            "Gujarati",
            "Maharashtrian",
            "Punjabi",
            "South Indian",
            "Bengali",
            "Chinese"
        ]

        for cuisine in cuisines:
            btn = QPushButton(cuisine)
            btn.clicked.connect(lambda _, c=cuisine: self.select_cuisine(c))
            layout.addWidget(btn)

        self.setLayout(layout)

    def select_cuisine(self, cuisine):
        session.cuisine = cuisine
        self.stack.setCurrentIndex(4)   # Next → MealPage
