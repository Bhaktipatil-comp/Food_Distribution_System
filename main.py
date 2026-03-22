import sys
from PyQt5.QtWidgets import QApplication, QStackedWidget

from login import LoginPage
from dashboard import DashboardPage
from meal_type import MealTypePage
from cuisine_page import CuisinePage
from meal_page import MealPage
from quantity_page import QuantityPage
from location_page import LocationPage
from confirm_page import ConfirmPage


app = QApplication(sys.argv)

stack = QStackedWidget()

pages = [
    LoginPage(stack),        # 0
    DashboardPage(stack),    # 1
    CuisinePage(stack),      # 2
    MealPage(stack),         # 3
    QuantityPage(stack),     # 4
    LocationPage(stack),     # 5
    ConfirmPage(stack)       # 6
]

for p in pages:
    stack.addWidget(p)

stack.setFixedSize(900, 600)
stack.setWindowTitle("Food Distribution System")
stack.show()

sys.exit(app.exec_())
