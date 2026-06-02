"""
Main application controller for the Hospital Management System.

This module contains the main UI class which manages all window navigation,
user interactions, and orchestrates the flow of data between the UI forms
and the database layer.
"""

import sys
import Database
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QApplication, QMessageBox
from patients.add_patient import AddPatientWindow
from patients.patient_information import PatientInfoWindow
from patients.patient_inf_edit import EditPatientWindow
from employees.add_employee import AddEmployeeWindow
from employees.employee_information import EmployeeInfoWindow
from employees.employee_inf_edit import EditEmployeeWindow

BASE_DIR = Path(__file__).resolve().parent


class UI(QMainWindow):
    """
    The main window of the application, serving as the central hub.

    This class loads the main menu UI and handles button clicks to open
    various sub-windows for adding, viewing, and editing records.
    """

    def __init__(self):
        """Initializes the main menu window and connects its buttons."""
        super(UI, self).__init__()

        uic.loadUi(BASE_DIR / "main.ui", self)

        self.setWindowTitle("Hospital Management")

        self.add_pt_order_Button.clicked.connect(self.add_pt_order)
        self.add_emp_order_Button.clicked.connect(self.add_emp_order)
        self.pt_inf_order_Button.clicked.connect(self.pt_inf_order)
        self.emp_inf_order_Button.clicked.connect(self.emp_inf_order)

        self.show()

    def add_pt_order(self):
        self.OpenAddPatientWindow()

    def add_emp_order(self):
        self.OpenAddEmployeeWindow()

    def pt_inf_order(self):
        self.OpenPatientInformationWindow()

    def emp_inf_order(self):
        self.OpenEmployeeInformationWindow()

    def OpenAddPatientWindow(self):
        """Creates, configures, and displays the 'Add Patient' window."""
        self.add_pt_window = AddPatientWindow()
        self.add_pt_window.show()

        self.add_pt_window.add_pt_Button.clicked.connect(self.add_patient)

        self.add_pt_window.pt_birthyear_comboBox.addItems(
            [str(year) for year in range(1900, 2026)]
        )
        self.add_pt_window.pt_birthmonth_comboBox.addItems(
            [
                "January",
                "February",
                "March",
                "April",
                "May",
                "June",
                "July",
                "August",
                "September",
                "October",
                "November",
                "December",
            ]
        )
        self.add_pt_window.pt_birthday_comboBox.addItems(
            [str(day) for day in range(1, 32)]
        )

    def OpenAddEmployeeWindow(self):
        """Creates, configures, and displays the 'Add Employee' window."""
        self.add_emp_window = AddEmployeeWindow()
        self.add_emp_window.show()

        self.add_emp_window.add_emp_Button.clicked.connect(self.add_employee)

        self.add_emp_window.emp_birthyear_comboBox.addItems(
            [str(year) for year in range(1900, 2026)]
        )
        self.add_emp_window.emp_birthmonth_comboBox.addItems(
            [
                "January",
                "February",
                "March",
                "April",
                "May",
                "June",
                "July",
                "August",
                "September",
                "October",
                "November",
                "December",
            ]
        )
        self.add_emp_window.emp_birthday_comboBox.addItems(
            [str(day) for day in range(1, 32)]
        )

    def OpenPatientInformationWindow(self):
        """Creates, configures, and displays the 'Patient Information' window."""
        self.pt_inf_window = PatientInfoWindow()
        self.pt_inf_window.show()

        self.patient_inf()

        self.pt_inf_window.edit_pt_inf_Button.clicked.connect(
            self.OpenPatientInformationEditWindow
        )

    def OpenEmployeeInformationWindow(self):
        """Creates, configures, and displays the 'Employee Information' window."""
        self.emp_inf_window = EmployeeInfoWindow()
        self.emp_inf_window.show()

        self.employee_inf()

        self.emp_inf_window.edit_emp_inf_Button.clicked.connect(
            self.OpenEmployeeInformationEditWindow
        )

    def OpenPatientInformationEditWindow(self):
        """Opens the edit window for a patient, pre-filled with their data."""
        self.pt_inf_window.close()
        self.pt_inf_edit_window = EditPatientWindow()
        self.pt_inf_edit_window.show()

        self.pt_inf_edit_window.pt_birthyear_e_comboBox.addItems(
            [str(year) for year in range(1900, 2026)]
        )
        self.pt_inf_edit_window.pt_brithmonth_e_comboBox.addItems(
            [
                "January",
                "February",
                "March",
                "April",
                "May",
                "June",
                "July",
                "August",
                "September",
                "October",
                "November",
                "December",
            ]
        )
        self.pt_inf_edit_window.pt_birthday_e_comboBox.addItems(
            [str(day) for day in range(1, 32)]
        )

        self.pt_inf_edit_window.pt_fn_e_lineEdit.setText(
            self.pt_inf_window.pt_fn_sh_d_label.text()
        )
        self.pt_inf_edit_window.pt_ln_e_lineEdit.setText(
            self.pt_inf_window.pt_ln_sh_d_label.text()
        )
        self.pt_inf_edit_window.pt_nid_e_lineEdit.setText(
            self.pt_inf_window.pt_nid_sh_d_label.text()
        )
        self.pt_inf_edit_window.pt_phone_e_lineEdit.setText(
            self.pt_inf_window.pt_phone_sh_d_label.text()
        )
        self.pt_inf_edit_window.pt_detail_e_textEdit.setText(
            self.pt_inf_window.pt_detail_sh_d_label.text()
        )

        self.pt_inf_edit_window.add_pt_e_Button.clicked.connect(self.edit_patient)

    def OpenEmployeeInformationEditWindow(self):
        """Opens the edit window for an employee, pre-filled with their data."""
        self.emp_inf_window.close()
        self.emp_inf_edit_window = EditEmployeeWindow()
        self.emp_inf_edit_window.show()

        self.emp_inf_edit_window.emp_birthyear_e_comboBox.addItems(
            [str(year) for year in range(1900, 2026)]
        )
        self.emp_inf_edit_window.emp_brithmonth_e_comboBox.addItems(
            [
                "January",
                "February",
                "March",
                "April",
                "May",
                "June",
                "July",
                "August",
                "September",
                "October",
                "November",
                "December",
            ]
        )
        self.emp_inf_edit_window.emp_birthday_e_comboBox.addItems(
            [str(day) for day in range(1, 32)]
        )

        self.emp_inf_edit_window.emp_fn_e_lineEdit.setText(
            self.emp_inf_window.emp_fn_sh_d_label.text()
        )
        self.emp_inf_edit_window.emp_ln_e_lineEdit.setText(
            self.emp_inf_window.emp_ln_sh_d_label.text()
        )
        self.emp_inf_edit_window.emp_nid_e_lineEdit.setText(
            self.emp_inf_window.emp_nid_sh_d_label.text()
        )
        self.emp_inf_edit_window.emp_id_e_lineEdit.setText(
            self.emp_inf_window.emp_id_sh_d_label.text()
        )
        self.emp_inf_edit_window.emp_phone_e_lineEdit.setText(
            self.emp_inf_window.emp_phone_sh_d_label.text()
        )
        self.emp_inf_edit_window.emp_diploma_e_lineEdit.setText(
            self.emp_inf_window.emp_diploma_sh_d_label.text()
        )

        self.emp_inf_edit_window.add_emp_e_Button.clicked.connect(self.edit_employee)

    def add_patient(self):
        """Gathers data from the 'Add Patient' form and saves it to the database."""
        try:
            window = self.add_pt_window
            first_name = window.pt_fn_lineEdit.text()
            last_name = window.pt_ln_lineEdit.text()
            national_id = window.pt_nid_lineEdit.text()
            phone_number = window.pt_phone_lineEdit.text()
            detail = window.pt_detail_textEdit.toPlainText()

            if not all([first_name, last_name, national_id, phone_number]):
                raise Exception("Please fill all required fields.")
            if not (
                window.pt_male_radioButton.isChecked()
                or window.pt_female_radioButton.isChecked()
            ):
                raise Exception("Please choose a gender.")

            gender = "Male" if window.pt_male_radioButton.isChecked() else "Female"
            year = window.pt_birthyear_comboBox.currentText()
            month_name = window.pt_birthmonth_comboBox.currentText()
            day = window.pt_birthday_comboBox.currentText()
            months_dict = {
                "January": "01",
                "February": "02",
                "March": "03",
                "April": "04",
                "May": "05",
                "June": "06",
                "July": "07",
                "August": "08",
                "September": "09",
                "October": "10",
                "November": "11",
                "December": "12",
            }
            day = day.zfill(2)
            month = months_dict.get(month_name, "01")
            birthdate = f"{year}-{month}-{day}"

            data = {
                "First_Name": first_name,
                "Last_Name": last_name,
                "Gender": gender,
                "National_ID": national_id,
                "Phone_Number": phone_number,
                "Birthdate": birthdate,
                "Detail": detail,
            }
            Database.insert_patient(data)
            self.add_pt_window.close()

        except Exception as e:
            self.show_error_message(str(e), "Input Error")

    def add_employee(self):
        """Gathers data from the 'Add Employee' form and saves it to the database."""
        try:
            window = self.add_emp_window
            first_name = window.emp_fn_lineEdit.text()
            last_name = window.emp_ln_lineEdit.text()
            national_id = window.emp_nid_lineEdit.text()
            phone_number = window.emp_phone_lineEdit.text()
            diploma = window.emp_diploma_lineEdit.text()
            Employee_id = window.emp_id_lineEdit.text()

            if not all(
                [first_name, last_name, national_id, phone_number, diploma, Employee_id]
            ):
                raise Exception("Please fill all required fields.")
            if not (
                window.emp_male_radioButton.isChecked()
                or window.emp_female_radioButton.isChecked()
            ):
                raise Exception("Please choose a gender.")

            gender = "Male" if window.emp_male_radioButton.isChecked() else "Female"
            year = window.emp_birthyear_comboBox.currentText()
            month_name = window.emp_birthmonth_comboBox.currentText()
            day = window.emp_birthday_comboBox.currentText()
            months_dict = {
                "January": "01",
                "February": "02",
                "March": "03",
                "April": "04",
                "May": "05",
                "June": "06",
                "July": "07",
                "August": "08",
                "September": "09",
                "October": "10",
                "November": "11",
                "December": "12",
            }
            day = day.zfill(2)
            month = months_dict.get(month_name, "01")
            birthdate = f"{year}-{month}-{day}"

            data = {
                "First_Name": first_name,
                "Last_Name": last_name,
                "Gender": gender,
                "National_ID": national_id,
                "Employee_ID": Employee_id,
                "Phone_Number": phone_number,
                "Diploma": diploma,
                "Birthdate": birthdate,
            }
            Database.insert_employee(data)
            self.add_emp_window.close()

        except Exception as e:
            self.show_error_message(str(e), "Input Error")

    def patient_inf(self):
        """Populates the patient search dropdown with data from the database."""
        self.pt_inf_window.pt_search_comboBox.addItem(f"Choose Patient Here!", None)
        for row in Database.patient_list():
            ID, first_name, last_name = row
            self.pt_inf_window.pt_search_comboBox.addItem(
                f"{first_name} {last_name}", ID
            )

        self.pt_inf_window.pt_search_comboBox.currentIndexChanged.connect(
            self.display_patient_info
        )

    def display_patient_info(self):
        """Displays the selected patient's details in the information window."""
        selected_id = self.pt_inf_window.pt_search_comboBox.currentData()
        if selected_id is None:
            self.pt_inf_window.pt_fn_sh_d_label.clear()
            self.pt_inf_window.pt_ln_sh_d_label.clear()
            self.pt_inf_window.pt_gender_sh_d_label.clear()
            self.pt_inf_window.pt_nid_sh_d_label.clear()
            self.pt_inf_window.pt_phone_sh_d_label.clear()
            self.pt_inf_window.pt_birthdate_sh_d_label.clear()
            self.pt_inf_window.pt_detail_sh_d_label.clear()
            return

        patient = Database.get_patient_by_id(selected_id)
        if patient:
            self.pt_inf_window.pt_fn_sh_d_label.setText(
                str(patient["First_Name"] or "")
            )
            self.pt_inf_window.pt_ln_sh_d_label.setText(str(patient["Last_Name"] or ""))
            self.pt_inf_window.pt_gender_sh_d_label.setText(
                str(patient["Gender"] or "")
            )
            self.pt_inf_window.pt_nid_sh_d_label.setText(
                str(patient["National_ID"] or "")
            )
            self.pt_inf_window.pt_phone_sh_d_label.setText(
                str(patient["Phone_Number"] or "")
            )
            self.pt_inf_window.pt_birthdate_sh_d_label.setText(
                str(patient["Birthdate"] or "")
            )
            self.pt_inf_window.pt_detail_sh_d_label.setText(
                str(patient["Detail"] or "")
            )

    def employee_inf(self):
        """Populates the employee search dropdown with data from the database."""
        self.emp_inf_window.emp_sh_comboBox.addItem(f"Choose Employee Here!", None)
        for row in Database.employee_list():
            ID, first_name, last_name = row
            self.emp_inf_window.emp_sh_comboBox.addItem(f"{first_name} {last_name}", ID)

        self.emp_inf_window.emp_sh_comboBox.currentIndexChanged.connect(
            self.display_employee_info
        )

    def display_employee_info(self):
        """Displays the selected employee's details in the information window."""
        selected_id = self.emp_inf_window.emp_sh_comboBox.currentData()
        if selected_id is None:
            self.emp_inf_window.emp_fn_sh_d_label.clear()
            self.emp_inf_window.emp_ln_sh_d_label.clear()
            self.emp_inf_window.emp_gender_sh_d_label.clear()
            self.emp_inf_window.emp_nid_sh_d_label.clear()
            self.emp_inf_window.emp_id_sh_d_label.clear()
            self.emp_inf_window.emp_phone_sh_d_label.clear()
            self.emp_inf_window.emp_diploma_sh_d_label.clear()
            self.emp_inf_window.emp_birthdate_sh_d_label.clear()
            return

        employee = Database.get_employee_by_id(selected_id)
        if employee:
            self.emp_inf_window.emp_fn_sh_d_label.setText(
                str(employee["First_Name"] or "")
            )
            self.emp_inf_window.emp_ln_sh_d_label.setText(
                str(employee["Last_Name"] or "")
            )
            self.emp_inf_window.emp_gender_sh_d_label.setText(
                str(employee["Gender"] or "")
            )
            self.emp_inf_window.emp_nid_sh_d_label.setText(
                str(employee["National_ID"] or "")
            )
            self.emp_inf_window.emp_id_sh_d_label.setText(
                str(employee["Employee_ID"] or "")
            )
            self.emp_inf_window.emp_phone_sh_d_label.setText(
                str(employee["Phone_Number"] or "")
            )
            self.emp_inf_window.emp_diploma_sh_d_label.setText(
                str(employee["Diploma"] or "")
            )
            self.emp_inf_window.emp_birthdate_sh_d_label.setText(
                str(employee["Birthdate"] or "")
            )

    def edit_patient(self):
        """Gathers edited data from the form and updates the patient record."""
        try:
            window = self.pt_inf_edit_window
            first_name = window.pt_fn_e_lineEdit.text()
            last_name = window.pt_ln_e_lineEdit.text()
            national_id = window.pt_nid_e_lineEdit.text()
            phone_number = window.pt_phone_e_lineEdit.text()
            detail = window.pt_detail_e_textEdit.toPlainText()
            ID = self.pt_inf_window.pt_search_comboBox.currentData()

            if not all([first_name, last_name, national_id, phone_number]):
                raise Exception("Please fill all required fields.")
            if not (
                window.pt_e_male_radioButton.isChecked()
                or window.pt_e_female_radioButton.isChecked()
            ):
                raise Exception("Please choose a gender.")

            gender = "Male" if window.pt_e_male_radioButton.isChecked() else "Female"
            year = window.pt_birthyear_e_comboBox.currentText()
            month_name = window.pt_brithmonth_e_comboBox.currentText()
            day = window.pt_birthday_e_comboBox.currentText()
            months_dict = {
                "January": "01",
                "February": "02",
                "March": "03",
                "April": "04",
                "May": "05",
                "June": "06",
                "July": "07",
                "August": "08",
                "September": "09",
                "October": "10",
                "November": "11",
                "December": "12",
            }
            day = day.zfill(2)
            month = months_dict.get(month_name, "01")
            birthdate = f"{year}-{month}-{day}"

            data = {
                "First_Name": first_name,
                "Last_Name": last_name,
                "Gender": gender,
                "National_ID": national_id,
                "Phone_Number": phone_number,
                "Birthdate": birthdate,
                "Detail": detail,
                "ID": ID,
            }
            Database.update_patient(data)
            self.pt_inf_edit_window.close()

        except Exception as e:
            self.show_error_message(str(e), "Input Error")

    def edit_employee(self):
        """Gathers edited data from the form and updates the employee record."""
        try:
            window = self.emp_inf_edit_window
            first_name = window.emp_fn_e_lineEdit.text()
            last_name = window.emp_ln_e_lineEdit.text()
            national_id = window.emp_nid_e_lineEdit.text()
            Employee_id = window.emp_id_e_lineEdit.text()
            phone_number = window.emp_phone_e_lineEdit.text()
            diploma = window.emp_diploma_e_lineEdit.text()
            ID = self.emp_inf_window.emp_sh_comboBox.currentData()

            if not all(
                [first_name, last_name, national_id, phone_number, diploma, Employee_id]
            ):
                raise Exception("Please fill all required fields.")
            if not (
                window.emp_e_male_radioButton.isChecked()
                or window.emp_e_female_radioButton.isChecked()
            ):
                raise Exception("Please choose a gender.")

            gender = "Male" if window.emp_e_male_radioButton.isChecked() else "Female"
            year = window.emp_birthyear_e_comboBox.currentText()
            month_name = window.emp_brithmonth_e_comboBox.currentText()
            day = window.emp_birthday_e_comboBox.currentText()
            months_dict = {
                "January": "01",
                "February": "02",
                "March": "03",
                "April": "04",
                "May": "05",
                "June": "06",
                "July": "07",
                "August": "08",
                "September": "09",
                "October": "10",
                "November": "11",
                "December": "12",
            }
            day = day.zfill(2)
            month = months_dict.get(month_name, "01")
            birthdate = f"{year}-{month}-{day}"

            data = {
                "First_Name": first_name,
                "Last_Name": last_name,
                "Gender": gender,
                "National_ID": national_id,
                "Employee_ID": Employee_id,
                "Phone_Number": phone_number,
                "Diploma": diploma,
                "Birthdate": birthdate,
                "ID": ID,
            }
            Database.update_employee(data)
            self.emp_inf_edit_window.close()

        except Exception as e:
            self.show_error_message(str(e), "Input Error")

    def show_error_message(self, message, title="Error"):
        """
        Displays a standardized error/warning message box.

        Args:
            message (str): The error message to display.
            title (str): The title of the message box window.
        """
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Icon.Warning)
        msg.setWindowTitle(title)
        msg.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg.setText(message)
        msg.exec()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    UIWindow = UI()
    sys.exit(app.exec())
