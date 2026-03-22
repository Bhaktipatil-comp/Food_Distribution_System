# meal_type.py
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from session import session


class MealTypePage(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack

        layout = QVBoxLayout()

        title = QLabel("Select Meal Type")
        title.setStyleSheet("font-size:18px; font-weight:bold;")

        veg_btn = QPushButton("Veg")
        nonveg_btn = QPushButton("Non-Veg")

        veg_btn.clicked.connect(lambda: self.select_type("Veg"))
        nonveg_btn.clicked.connect(lambda: self.select_type("Non-Veg"))

        layout.addWidget(title)
        layout.addWidget(veg_btn)
        layout.addWidget(nonveg_btn)

        self.setLayout(layout)

    def select_type(self, meal_type):
        session.meal_type = meal_type
        self.stack.setCurrentIndex(3)  # → CuisinePage
