from PyQt5.QtWidgets import *
from session import Session

class CuisinePage(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent

        cuisines = [
            "Maharashtrian", "Gujarati", "Punjabi",
            "South Indian", "Bengali", "Chinese"
        ]

        layout = QVBoxLayout()
        for c in cuisines:
            btn = QPushButton(c)
            btn.clicked.connect(lambda _, x=c: self.select(x))
            layout.addWidget(btn)

        self.setLayout(layout)

    def select(self, cuisine):
        Session.order["cuisine"] = cuisine
        from order_page import OrderPage
        self.next = OrderPage(self.parent)
        self.next.show()
        self.close()
