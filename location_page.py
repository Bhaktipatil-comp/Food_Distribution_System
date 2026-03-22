from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QMessageBox
from session import session
from utils import valid_mobile

class LocationPage(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack

        layout = QVBoxLayout()
        self.loc = QLineEdit()
        self.mob = QLineEdit()

        self.loc.setPlaceholderText("Location")
        self.mob.setPlaceholderText("Mobile Number")

        btn = QPushButton("Confirm")
        btn.clicked.connect(self.next)

        layout.addWidget(self.loc)
        layout.addWidget(self.mob)
        layout.addWidget(btn)
        self.setLayout(layout)

    def next(self):
        if not valid_mobile(self.mob.text()):
            QMessageBox.warning(self,"Error","Invalid Mobile")
            return
        session.order["location"] = self.loc.text()
        session.order["mobile"] = self.mob.text()
        self.stack.setCurrentIndex(6)
