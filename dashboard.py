from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QHBoxLayout
from session import session

class DashboardPage(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack

        layout = QVBoxLayout()

        top = QHBoxLayout()
        top.addWidget(QLabel("Food Dashboard"))
        top.addStretch()
        top.addWidget(QLabel(session.username))
        logout = QPushButton("⭕")
        logout.clicked.connect(lambda: stack.setCurrentIndex(0))
        top.addWidget(logout)

        layout.addLayout(top)

        veg = QPushButton("Veg")
        nonveg = QPushButton("Non-Veg")

        veg.clicked.connect(lambda: self.select("Veg"))
        nonveg.clicked.connect(lambda: self.select("Non-Veg"))

        layout.addWidget(veg)
        layout.addWidget(nonveg)
        self.setLayout(layout)

    def select(self, cat):
        if session.blocked:
            return
        session.order = {"category": cat}
        self.stack.setCurrentIndex(2)
