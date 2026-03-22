from PyQt5.QtWidgets import *
from utils import validate_email, validate_password
from session import Session


class RegisterPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Register")
        self.setFixedSize(400, 400)
        self.init_ui()

    def init_ui(self):
        title = QLabel("Register New Account")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:18px;font-weight:bold;")

        self.name = QLineEdit()
        self.name.setPlaceholderText("Full Name")
        self.email = QLineEdit()
        self.email.setPlaceholderText("Email")
        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)

        self.role = QComboBox()
        self.role.addItems(["Select Role", "Meal", "Beneficiary"])

        register_btn = QPushButton("Register")
        register_btn.setStyleSheet("background:#27ae60;color:white;padding:10px;border-radius:5px;")
        register_btn.clicked.connect(self.register)

        back_btn = QPushButton("Back to Login")
        back_btn.setStyleSheet("background:#2980b9;color:white;padding:10px;border-radius:5px;")
        back_btn.clicked.connect(self.back_to_login)

        layout = QVBoxLayout()
        layout.setSpacing(12)
        layout.addWidget(title)
        layout.addWidget(self.name)
        layout.addWidget(self.email)
        layout.addWidget(self.password)
        layout.addWidget(self.role)
        layout.addWidget(register_btn)
        layout.addWidget(back_btn)
        self.setLayout(layout)

    def register(self):
        name = self.name.text()
        email = self.email.text()
        password = self.password.text()
        if not name:
            QMessageBox.warning(self, "Error", "Enter full name")
            return
        if not validate_email(email):
            QMessageBox.warning(self, "Error", "Invalid email")
            return
        if not validate_password(password):
            QMessageBox.warning(self, "Error", "Password must have 6+ chars & 1 special char")
            return
        if self.role.currentIndex() == 0:
            QMessageBox.warning(self, "Error", "Select role")
            return

        QMessageBox.information(self, "Success", "Registration Successful")
        self.back_to_login()

    def back_to_login(self):
        from login import LoginPage
        self.login_page = LoginPage()
        self.login_page.show()
        self.close()
