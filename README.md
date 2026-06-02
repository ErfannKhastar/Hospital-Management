# 🏥 Hospital Management System (PyQt6 & MySQL)

A comprehensive desktop application for managing hospital records, including patient and employee information. Built with Python, this project uses the **PyQt6** framework for a multi-window graphical user interface (GUI) and a **MySQL** database for robust data storage and management. It provides a complete CRUD (Create, Read, Update) workflow in a highly modular architecture.

<p align="center">
    <img src="./Screenshot1.png" alt="App Screenshot Main" width="350"/>
</p>
<p align="center">
    <img src="./Screenshot2.png" alt="App Screenshot Add" width="400"/>
    <img src="./Screenshot3.png" alt="App Screenshot Info" width="400"/>
</p>

---

## 🚀 Features

| Feature | Description |
| :--- | :--- |
| 👥 **Modular Management** | Separate, dedicated modules and directories (`patients/` and `employees/`) for clean data management. |
| ➕ **Create Records** | Intuitive forms for adding new patients and employees with detailed information (e.g., gender, National ID, birthdate). |
| 🔍 **Search & View** | Easily search for existing records from a dynamic dropdown list and view their complete information in a clean display. |
| ✏️ **Update Records** | Seamless editing capabilities to modify existing profiles, with forms pre-filled with the current data. |
| 🛡️ **Secure Credentials** | Database credentials are kept secure and out of the source code using a `.env` file. |
| 🗄️ **Automated Setup** | An automated script (`Database.py`) to instantly initialize your MySQL database and necessary tables. |

---

## 🛠️ Technologies Used

- **Python 3**: Core application logic.
- **PyQt6**: For designing and rendering the complex multi-window GUI.
- **MySQL**: Relational database used for structured data storage.
- **mysql-connector-python**: The official MySQL driver for Python to handle database communication.
- **python-dotenv**: To securely load environment variables and database credentials.

---

## 📦 Requirements & Installation

To run this application, you need **Python 3** and a running **MySQL server**. It is highly recommended to use a virtual environment (`.venv`).

1. **Clone the Repository:**
   ```bash
   git clone <your-repository-url>
   cd <repository-folder>
   ```

2. **Set Up the Environment File:**
   In the root directory of the project, create a file named `.env` and add your MySQL database credentials:
   ```env
   DB_HOST=localhost
   DB_USER=root
   DB_PORT=3306
   DB_PASSWORD=your_mysql_password
   DB_NAME=hospital
   ```

3. **Install Dependencies:**
   Install the required libraries using the provided requirements file:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the Database:**
   Run the database script once to create the `hospital` database and the required `Patient` and `Employee` tables:
   ```bash
   python src/Database.py
   ```

5. **Run the Application:**
   Once the setup is complete, launch the main application:
   ```bash
   python src/main.py
   ```

---

## 🏗️ Application Architecture

- **`src/main.py`**: The entry point and main controller. It handles all window management, user interactions, and calls to the database layer.
- **`src/Database.py`**: The Data Access Layer. Contains all functions for MySQL communication, initial schema creation, and CRUD operations.
- **`src/patients/` & `src/employees/`**: Sub-packages containing the modular UI files (`.ui`) and their respective Python controller classes for handling specific views.

---

## 🤝 Support & Feedback

If you found this project helpful or interesting, please consider giving it a **Star** ⭐️ on GitHub! 
Feel free to open an issue or leave a comment if you have any suggestions, feedback, or found a bug. Your input helps make this project better.

## 📬 Contact Me

Let's connect! You can find my links and reach out to me through my GitHub profile bio:
- Check out my [GitHub Profile](https://github.com/ErfannKhastar) for Email, Telegram, LinkedIn, and Instagram links.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.