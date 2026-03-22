from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QSpinBox, QPushButton
from session import session

class QuantityPage(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack

        layout = QVBoxLayout()
        self.label = QLabel()
        self.qty = QSpinBox()
        self.qty.setRange(1, 10)

        btn = QPushButton("Next")
        btn.clicked.connect(self.next)

        layout.addWidget(self.label)
        layout.addWidget(self.qty)
        layout.addWidget(btn)
        self.setLayout(layout)

    def showEvent(self, e):
        self.label.setText(str(session.order))

    def next(self):
        session.order["quantity"] = self.qty.value()
        self.stack.setCurrentIndex(5)
