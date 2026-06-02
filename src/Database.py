"""
Data Access Layer for the Hospital Management application.

This module handles all interactions with the MySQL database, including
establishing connections, creating the initial schema (database and tables),
and performing all CRUD (Create, Read, Update, Delete) operations for
patients and employees.
"""

import mysql.connector
from dotenv import load_dotenv
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")


def connect():
    """
    Establishes and returns a connection to the MySQL database.

    Uses credentials stored in the .env file.

    Returns:
        mysql.connector.connection: The database connection object.
    """
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        port=int(os.getenv("DB_PORT")),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )


def mydb():
    """
    Initializes the database and tables if they don't exist.

    Connects to MySQL server, creates the 'hospital' database, and then
    creates the 'Patient' and 'Employee' tables with the required schema.
    """
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        port=int(os.getenv("DB_PORT")),
        password=os.getenv("DB_PASSWORD"),
    )

    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS hospital")
    cursor.execute("USE hospital")
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS Patient(
        ID INT AUTO_INCREMENT PRIMARY KEY,
        First_Name VARCHAR(20),
        Last_Name VARCHAR(30),
        Gender VARCHAR(10),
        National_ID VARCHAR(15),
        Phone_Number VARCHAR(15),
        Birthdate VARCHAR(20),
        Detail VARCHAR(100)
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS Employee(
        ID INT AUTO_INCREMENT PRIMARY KEY,
        First_Name VARCHAR(20),
        Last_Name VARCHAR(30),
        Gender VARCHAR(10),
        National_ID VARCHAR(15),
        Employee_ID VARCHAR(15),
        Phone_Number VARCHAR(15),
        Diploma VARCHAR(25),
        Birthdate VARCHAR(20)
        )
        """
    )
    cursor.close()
    conn.close()


def insert_patient(data: dict):
    """
    Inserts a new patient record into the 'Patient' table.

    Args:
        data (dict): A dictionary containing all patient information.
    """
    conn = connect()
    cursor = conn.cursor()
    query = """
        INSERT INTO Patient
        (First_Name, Last_Name, Gender, National_ID, Phone_Number, Birthdate, Detail)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    values = (
        data["First_Name"],
        data["Last_Name"],
        data["Gender"],
        data["National_ID"],
        data["Phone_Number"],
        data["Birthdate"],
        data["Detail"],
    )
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()


def insert_employee(data: dict):
    """
    Inserts a new employee record into the 'Employee' table.

    Args:
        data (dict): A dictionary containing all employee information.
    """
    conn = connect()
    cursor = conn.cursor()
    query = """
        INSERT INTO Employee
        (First_Name, Last_Name, Gender, National_ID, Employee_ID, Phone_Number, Diploma, Birthdate)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    values = (
        data["First_Name"],
        data["Last_Name"],
        data["Gender"],
        data["National_ID"],
        data["Employee_ID"],
        data["Phone_Number"],
        data["Diploma"],
        data["Birthdate"],
    )
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()


def patient_list():
    """
    Retrieves a list of all patients to populate search dropdowns.

    Returns:
        list: A list of tuples, where each tuple is (ID, First_Name, Last_Name).
    """
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT ID, First_Name, Last_Name FROM Patient")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def get_patient_by_id(patient_id):
    """
    Fetches the complete record for a single patient by their ID.

    Args:
        patient_id (int): The primary key ID of the patient.

    Returns:
        dict: A dictionary containing all columns for the specified patient.
    """
    conn = connect()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Patient WHERE ID=%s", (patient_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row


def update_patient(data: dict):
    """
    Updates an existing patient's record in the database.

    Args:
        data (dict): A dictionary containing the updated patient information,
                     including the patient's 'ID'.
    """
    conn = connect()
    cursor = conn.cursor()
    query = """
        UPDATE Patient SET
            First_Name = %s,
            Last_Name = %s,
            Gender = %s,
            National_ID = %s,
            Phone_Number = %s,
            Birthdate = %s,
            Detail = %s
        WHERE ID = %s
    """
    values = (
        data["First_Name"],
        data["Last_Name"],
        data["Gender"],
        data["National_ID"],
        data["Phone_Number"],
        data["Birthdate"],
        data["Detail"],
        data["ID"],
    )
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()


def employee_list():
    """
    Retrieves a list of all employees to populate search dropdowns.

    Returns:
        list: A list of tuples, where each tuple is (ID, First_Name, Last_Name).
    """
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT ID, First_Name, Last_Name FROM Employee")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def get_employee_by_id(employee_id):
    """
    Fetches the complete record for a single employee by their ID.

    Args:
        employee_id (int): The primary key ID of the employee.

    Returns:
        dict: A dictionary containing all columns for the specified employee.
    """
    conn = connect()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Employee WHERE ID=%s", (employee_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row


def update_employee(data: dict):
    """
    Updates an existing employee's record in the database.

    Args:
        data (dict): A dictionary containing the updated employee information,
                     including the employee's 'ID'.
    """
    conn = connect()
    cursor = conn.cursor()
    query = """
        UPDATE Employee SET
            First_Name = %s,
            Last_Name = %s,
            Gender = %s,
            National_ID = %s,
            Employee_ID = %s,
            Phone_Number = %s,
            Diploma = %s,
            Birthdate = %s
        WHERE ID = %s
    """
    values = (
        data["First_Name"],
        data["Last_Name"],
        data["Gender"],
        data["National_ID"],
        data["Employee_ID"],
        data["Phone_Number"],
        data["Diploma"],
        data["Birthdate"],
        data["ID"],
    )
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()


mydb()
