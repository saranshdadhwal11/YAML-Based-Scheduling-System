import sqlite3
import os

import matplotlib
matplotlib.use("TkAgg")

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


DATABASE_FILE = "employees.db"


# ==========================================
# GET EMPLOYEE ANALYTICS
# ==========================================

def get_analytics():

    conn = sqlite3.connect(DATABASE_FILE)

    try:
        cursor = conn.cursor()

        # Total employees
        cursor.execute("""
            SELECT COUNT(*)
            FROM employees
        """)

        total_employees = cursor.fetchone()[0]

        # Total salary
        cursor.execute("""
            SELECT COALESCE(SUM(salary), 0)
            FROM employees
        """)

        total_salary = cursor.fetchone()[0]

        # Average salary
        cursor.execute("""
            SELECT COALESCE(AVG(salary), 0)
            FROM employees
        """)

        average_salary = cursor.fetchone()[0]

        # Department-wise employee count
        cursor.execute("""
            SELECT
                COALESCE(department, 'Unknown'),
                COUNT(*)
            FROM employees
            GROUP BY department
            ORDER BY COUNT(*) DESC
        """)

        department_data = cursor.fetchall()

        return {
            "total_employees": total_employees,
            "total_salary": total_salary,
            "average_salary": average_salary,
            "departments": department_data
        }

    finally:
        conn.close()


# ==========================================
# DRAW DEPARTMENT CHART
# ==========================================

def draw_department_chart(parent, department_data):

    figure = Figure(figsize=(7, 3.5), dpi=100)

    axis = figure.add_subplot(111)

    if department_data:

        departments = [
            item[0] for item in department_data
        ]

        employee_counts = [
            item[1] for item in department_data
        ]

        axis.bar(departments, employee_counts)

        axis.set_title("Department-wise Employee Count")
        axis.set_xlabel("Department")
        axis.set_ylabel("Number of Employees")

        axis.tick_params(axis="x", rotation=20)

    else:

        axis.text(
            0.5,
            0.5,
            "No employee data available",
            horizontalalignment="center",
            verticalalignment="center",
            transform=axis.transAxes
        )

        axis.set_axis_off()

    figure.tight_layout()

    canvas = FigureCanvasTkAgg(
        figure,
        master=parent
    )

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )

    return canvas