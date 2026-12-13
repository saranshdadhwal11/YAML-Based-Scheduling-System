import logging
import os
import re
import sqlite3
import pandas as pd

from database import DATABASE_FILE


os.makedirs("reports", exist_ok=True)
os.makedirs("logs", exist_ok=True)


logging.basicConfig(
    filename="logs/execution.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def generate_report(query, report_name="Employee_Report"):

    try:

        # Only SELECT queries are allowed
        if not query.strip().lower().startswith("select"):
            raise ValueError("Only SELECT queries are allowed.")

        # Make filename safe
        safe_name = re.sub(
            r"[^A-Za-z0-9_-]+",
            "_",
            report_name.strip()
        ).strip("_") or "Report"

        # Execute SQL query
        with sqlite3.connect(DATABASE_FILE) as conn:

            dataframe = pd.read_sql_query(query, conn)

        # Generate CSV report
        csv_path = os.path.join(
            "reports",
            f"{safe_name}.csv"
        )

        dataframe.to_csv(
            csv_path,
            index=False,
            encoding="utf-8-sig"
        )

        # Generate Excel report
        excel_path = os.path.join(
            "reports",
            f"{safe_name}.xlsx"
        )

        dataframe.to_excel(
            excel_path,
            index=False
        )

        logging.info(
            "Report generated successfully: %s",
            safe_name
        )

        return True

    except Exception:

        logging.exception("Report generation failed")

        return False