from pathlib import Path
from PyQt6.QtWidgets import QMainWindow
from PyQt6 import uic

BASE_DIR = Path(__file__).resolve().parent

class AddEmployeeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(BASE_DIR / "add_employee.ui", self)