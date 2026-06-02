from pathlib import Path
from PyQt6.QtWidgets import QMainWindow
from PyQt6 import uic

BASE_DIR = Path(__file__).resolve().parent

class EditEmployeeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(BASE_DIR / "employee_inf_edit.ui", self)