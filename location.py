import re
from PyQt5.QtWidgets import *
from session import Session

class LocationPage(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent

        self.location = QLineEdit()
        self.location.setPlaceholderText("Enter Location")

        self.mobile = QLineEdit()
        self.mobile.setPlaceholderText("Mobile Number")

        btn = QPushButton("Confirm")
        btn.clicked.connect(self.save)

        layout = QVBoxLayout()
        layout.addWidget(self.location)
        layout.addWidget(self.mobile)
        layout.addWidget(btn)
        self.setLayout(layout)

    def save(self):
        if not re.match(r'^[6-9]\d{9}$', self.mobile.text()):
            QMessageBox.warning(self, "Error", "Invalid mobile number")
            return

        Session.order["location"] = self.location.text()
        Session.order["mobile"] = self.mobile.text()

        from confirm import ConfirmPage
        self.next = ConfirmPage(self.parent)
        self.next.show()
        self.close()
