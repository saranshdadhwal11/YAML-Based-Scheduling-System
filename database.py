import sqlite3

DATABASE_FILE = "employees.db"


def get_connection():
    return sqlite3.connect(DATABASE_FILE)


def create_database():

    with get_connection() as conn:

        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                department TEXT,
                salary REAL
            )
        """)

        cursor.execute("SELECT COUNT(*) FROM employees")

        count = cursor.fetchone()[0]

        if count == 0:

            employees = [
                ("Rahul Sharma", "IT", 35000),
                ("Priya Verma", "HR", 40000),
                ("Aman Kumar", "Finance", 30000),
                ("Neha Singh", "IT", 45000),
                ("Karan Gupta", "Sales", 38000)
            ]

            cursor.executemany("""
                INSERT INTO employees
                (name, department, salary)
                VALUES (?, ?, ?)
            """, employees)

        conn.commit()

    print("Database ready!")