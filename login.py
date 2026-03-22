from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from session import session

class LoginPage(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Login"))

        self.user = QLineEdit()
        self.user.setPlaceholderText("Username")

        btn = QPushButton("Login")
        btn.clicked.connect(self.login)

        layout.addWidget(self.user)
        layout.addWidget(btn)
        self.setLayout(layout)

    def login(self):
        session.username = self.user.text()
        self.stack.setCurrentIndex(1)
