# YAML-Based Scheduling System

A Python-based desktop application that automates report generation and scheduling using SQL queries, SQLite database, YAML configuration, and Excel/CSV reporting.

## 📌 Project Overview

The YAML-Based Scheduling System is designed to automate employee data reporting.

It provides a graphical user interface (GUI) where users can write SQL queries, generate reports in CSV and Excel formats, and schedule automated reports based on daily, weekly, or monthly requirements.

The system uses SQLite to store employee records and YAML to save scheduling configurations.

## ✨ Key Features

- **Employee Database:** Stores employee information using SQLite.
- **SQL Query Execution:** Allows users to execute custom SELECT queries.
- **Automated Report Generation:** Generates CSV and Excel reports.
- **Report Scheduling:** Supports daily, weekly, and monthly scheduling.
- **YAML Configuration:** Saves and manages report schedules using YAML.
- **Graphical User Interface:** Interactive desktop application built using Tkinter.
- **Employee Analytics:** Calculates total employees, total salary, average salary, and department-wise employee count.
- **Execution Logging:** Maintains logs of report generation and scheduling activities.
- **Input Validation:** Validates report names, SQL queries, and scheduling times.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Tkinter | Graphical User Interface |
| SQLite | Employee Database |
| SQL | Data Querying |
| PyYAML | YAML Configuration Management |
| Pandas | Data Processing |
| OpenPyXL | Excel Report Generation |
| APScheduler | Automated Report Scheduling |
| Matplotlib | Data Visualization |

## 📂 Project Structure

```text
YAML-Based-Scheduling-System/
│
├── main.py
├── database.py
├── analytics.py
├── report_generator.py
├── scheduler.py
│
├── config.yaml
├── employees.db
├── requirements.txt
│
├── reports/
│   ├── Employee_Report.csv
│   ├── Employee_Report.xlsx
│   ├── Employee_id.csv
│   └── Employee_id.xlsx
│
└── logs/
    └── execution.log
```

## ⚙️ How the Project Works

1. The application initializes the SQLite employee database.
2. Users open the desktop application through Tkinter.
3. Users enter a report name and SQL SELECT query.
4. The system executes the query on the SQLite database.
5. Pandas processes the retrieved employee records.
6. Reports are generated in CSV and Excel formats.
7. Users configure report schedules through the GUI.
8. Scheduling information is saved in `config.yaml`.
9. APScheduler automatically executes reports according to the configured schedule.
10. Execution activities and errors are recorded in log files.

## 🗄️ Database Structure

**Database:** `employees.db`

**Table:** `employees`

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Employee ID |
| name | TEXT | Employee Name |
| department | TEXT | Employee Department |
| salary | REAL | Employee Salary |

The database is initialized using Python's SQLite3 library.

If the employee table is empty, the application inserts five sample employee records.

## 📅 Scheduling System

The application supports three scheduling frequencies:

- **Daily:** Generates reports every day at the configured time.
- **Weekly:** Generates reports on a selected weekday.
- **Monthly:** Generates reports on a selected day of the month.

Scheduling details are stored in `config.yaml`.

Example:

```yaml
schedules:
  - name: Employee_Report
    query: SELECT * FROM employees
    frequency: daily
    time: "09:00"
    enabled: true
```

## 📊 Report Generation

The system generates two types of reports:

**1. CSV Reports**
- Stores employee records in CSV format.
- Can be opened using Excel or other spreadsheet applications.

**2. Excel Reports**
- Generates `.xlsx` files.
- Provides structured employee data for further analysis.

All generated reports are stored in the `reports/` directory.

## 📈 Employee Analytics

The analytics module calculates:

- Total Number of Employees
- Total Salary
- Average Employee Salary
- Department-wise Employee Count

Matplotlib is used to visualize department-wise employee distribution.

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd YAML
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

For the analytics visualization module, install Matplotlib separately if it is not already installed:

```bash
pip install matplotlib
```

### 6. Run the Application

```bash
python main.py
```

The Tkinter desktop application will open.

## 🔒 Security and Validation

- Only SQL SELECT queries are accepted for report generation.
- Report names are sanitized before creating files.
- Scheduling time is validated using the HH:MM format.
- YAML configuration is loaded using PyYAML's safe loading functionality.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Python desktop application development.
- SQLite database management.
- SQL query execution.
- YAML configuration handling.
- Automated task scheduling.
- CSV and Excel report generation.
- Data processing using Pandas.
- Data visualization using Matplotlib.
- Error handling and execution logging.

## 🔮 Future Enhancements

- Add employee data import functionality.
- Introduce email-based automated report delivery.
- Add more advanced employee analytics.
- Implement report export filters.
- Develop a web-based version of the application.
- Add support for additional database systems.

## 👨‍💻 Author

**Saransh Dadhwal**

GitHub: [saranshdadhwal11](https://github.com/saranshdadhwal11)

---

⭐ If you find this project useful, consider giving the repository a star!

**Developed using Python, SQLite, YAML and Pandas.**
