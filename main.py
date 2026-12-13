import tkinter as tk
from tkinter import ttk, messagebox
import yaml

from database import create_database
from report_generator import generate_report
from scheduler import start_scheduler


class SchedulingApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "YAML-Based Scheduling System"
        )

        self.root.geometry("900x700")

        self.scheduler = None

        self.create_widgets()

        self.load_config()

    # --------------------------------
    # GUI
    # --------------------------------

    def create_widgets(self):

        outer = ttk.Frame(self.root)

        outer.pack(
            fill="both",
            expand=True
        )

        self.canvas = tk.Canvas(
            outer,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            outer,
            orient="vertical",
            command=self.canvas.yview
        )

        self.content = ttk.Frame(
            self.canvas,
            padding=15
        )

        self.content.bind(
            "<Configure>",
            lambda event: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.window_id = self.canvas.create_window(
            (0, 0),
            window=self.content,
            anchor="nw"
        )

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        self.canvas.bind(
            "<Configure>",
            lambda event: self.canvas.itemconfigure(
                self.window_id,
                width=event.width
            )
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.bind(
            "<Enter>",
            self.enable_scroll
        )

        self.canvas.bind(
            "<Leave>",
            self.disable_scroll
        )

        # Header
        ttk.Label(
            self.content,
            text="YAML-Based Scheduling System",
            font=("Arial", 20, "bold")
        ).pack(
            anchor="w"
        )

        ttk.Label(
            self.content,
            text="Automated Report Generation and Scheduling"
        ).pack(
            anchor="w",
            pady=(5, 15)
        )

        # Report settings
        report_frame = ttk.LabelFrame(
            self.content,
            text="Report Settings",
            padding=12
        )

        report_frame.pack(
            fill="x",
            pady=8
        )

        report_frame.columnconfigure(
            1,
            weight=1
        )

        ttk.Label(
            report_frame,
            text="Report Name:"
        ).grid(
            row=0,
            column=0,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.name_entry = ttk.Entry(
            report_frame
        )

        self.name_entry.insert(
            0,
            "Employee_Report"
        )

        self.name_entry.grid(
            row=0,
            column=1,
            padx=5,
            pady=5,
            sticky="ew"
        )

        ttk.Label(
            report_frame,
            text="SQL Query:"
        ).grid(
            row=1,
            column=0,
            padx=5,
            pady=5,
            sticky="nw"
        )

        self.query_text = tk.Text(
            report_frame,
            height=4,
            wrap="word"
        )

        self.query_text.insert(
            "1.0",
            "SELECT id, name, department, salary "
            "FROM employees ORDER BY id"
        )

        self.query_text.grid(
            row=1,
            column=1,
            padx=5,
            pady=5,
            sticky="ew"
        )

        ttk.Button(
            report_frame,
            text="Test Report (CSV + Excel)",
            command=self.test_report
        ).grid(
            row=2,
            column=1,
            padx=5,
            pady=10,
            sticky="w"
        )

        # Scheduling settings
        schedule_frame = ttk.LabelFrame(
            self.content,
            text="Schedule Configuration",
            padding=12
        )

        schedule_frame.pack(
            fill="x",
            pady=8
        )

        schedule_frame.columnconfigure(
            1,
            weight=1
        )

        ttk.Label(
            schedule_frame,
            text="Frequency:"
        ).grid(
            row=0,
            column=0,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.frequency = tk.StringVar(
            value="daily"
        )

        self.frequency_combo = ttk.Combobox(
            schedule_frame,
            textvariable=self.frequency,
            values=[
                "daily",
                "weekly",
                "monthly"
            ],
            state="readonly"
        )

        self.frequency_combo.grid(
            row=0,
            column=1,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.frequency_combo.bind(
            "<<ComboboxSelected>>",
            self.update_day_field
        )

        ttk.Label(
            schedule_frame,
            text="Time (HH:MM):"
        ).grid(
            row=1,
            column=0,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.time_entry = ttk.Entry(
            schedule_frame,
            width=20
        )

        self.time_entry.insert(
            0,
            "09:00"
        )

        self.time_entry.grid(
            row=1,
            column=1,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.day_label = ttk.Label(
            schedule_frame,
            text="Day:"
        )

        self.day_label.grid(
            row=2,
            column=0,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.day_value = tk.StringVar(
            value="Not required"
        )

        self.day_combo = ttk.Combobox(
            schedule_frame,
            textvariable=self.day_value,
            state="readonly",
            width=20
        )

        self.day_combo.grid(
            row=2,
            column=1,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.update_day_field()

        ttk.Button(
            schedule_frame,
            text="Save Schedule to config.yaml",
            command=self.save_schedule
        ).grid(
            row=3,
            column=1,
            padx=5,
            pady=10,
            sticky="w"
        )

        ttk.Button(
            schedule_frame,
            text="Start Scheduler",
            command=self.start_schedule
        ).grid(
            row=4,
            column=1,
            padx=5,
            pady=5,
            sticky="w"
        )

        # Configuration preview
        config_frame = ttk.LabelFrame(
            self.content,
            text="Saved YAML Configuration",
            padding=12
        )

        config_frame.pack(
            fill="x",
            pady=8
        )

        self.config_preview = tk.Text(
            config_frame,
            height=9,
            wrap="word",
            state="disabled"
        )

        self.config_preview.pack(
            fill="x",
            expand=True
        )

        ttk.Label(
            self.content,
            text="Reports: reports/ | Logs: logs/execution.log"
        ).pack(
            anchor="w",
            pady=10
        )

        self.status = ttk.Label(
            self.content,
            text="Status: Ready",
            relief="sunken",
            padding=8
        )

        self.status.pack(
            fill="x",
            pady=8
        )

    # --------------------------------
    # SCROLLING
    # --------------------------------

    def enable_scroll(self, event=None):

        self.canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )

    def disable_scroll(self, event=None):

        self.canvas.unbind_all(
            "<MouseWheel>"
        )

    def on_mousewheel(self, event):

        self.canvas.yview_scroll(
            int(-event.delta / 120),
            "units"
        )

    # --------------------------------
    # DAY SELECTION
    # --------------------------------

    def update_day_field(self, event=None):

        frequency = self.frequency.get()

        if frequency == "weekly":

            self.day_label.config(
                text="Weekday:"
            )

            self.day_combo.config(
                values=[
                    "mon", "tue", "wed",
                    "thu", "fri", "sat", "sun"
                ]
            )

            self.day_value.set("mon")

        elif frequency == "monthly":

            self.day_label.config(
                text="Day of Month:"
            )

            self.day_combo.config(
                values=[
                    str(day)
                    for day in range(1, 29)
                ]
            )

            self.day_value.set("1")

        else:

            self.day_label.config(
                text="Day:"
            )

            self.day_combo.config(
                values=["Not required"]
            )

            self.day_value.set("Not required")

    # --------------------------------
    # INPUT VALIDATION
    # --------------------------------

    def get_inputs(self):

        name = self.name_entry.get().strip()

        query = self.query_text.get(
            "1.0",
            "end"
        ).strip()

        if not name:

            raise ValueError(
                "Please enter a report name."
            )

        if not query:

            raise ValueError(
                "Please enter a SQL query."
            )

        if not query.lower().startswith("select"):

            raise ValueError(
                "Only SELECT queries are allowed."
            )

        return name, query

    # --------------------------------
    # TEST REPORT
    # --------------------------------

    def test_report(self):

        try:

            name, query = self.get_inputs()

            success = generate_report(
                query,
                name
            )

            if success:

                self.status.config(
                    text="Status: Report generated successfully"
                )

                messagebox.showinfo(
                    "Success",
                    "CSV and Excel reports generated successfully!"
                )

            else:

                messagebox.showerror(
                    "Report Error",
                    "Report generation failed. "
                    "Check logs/execution.log."
                )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # --------------------------------
    # SAVE SCHEDULE
    # --------------------------------

    def save_schedule(self):

        try:

            name, query = self.get_inputs()

            time_value = self.time_entry.get().strip()

            try:

                hour_text, minute_text = time_value.split(":")

                hour = int(hour_text)
                minute = int(minute_text)

                if not (
                    0 <= hour <= 23
                    and 0 <= minute <= 59
                ):
                    raise ValueError

            except ValueError:

                raise ValueError(
                    "Enter time in HH:MM format, e.g. 09:30."
                )

            frequency = self.frequency.get()

            schedule = {
                "name": name,
                "query": query,
                "frequency": frequency,
                "time": f"{hour:02d}:{minute:02d}",
                "enabled": True
            }

            if frequency == "weekly":

                schedule["day"] = self.day_value.get()

            elif frequency == "monthly":

                schedule["day"] = int(
                    self.day_value.get()
                )

            try:

                with open(
                    "config.yaml",
                    "r",
                    encoding="utf-8"
                ) as file:

                    config = yaml.safe_load(file) or {}

            except FileNotFoundError:

                config = {}

            schedules = config.get(
                "schedules",
                []
            )

            # Replace same-name schedule
            schedules = [
                item for item in schedules
                if item.get("name") != name
            ]

            schedules.append(schedule)

            with open(
                "config.yaml",
                "w",
                encoding="utf-8"
            ) as file:

                yaml.safe_dump(
                    {"schedules": schedules},
                    file,
                    sort_keys=False
                )

            self.load_config()

            self.status.config(
                text=f"Status: Schedule saved for {name}"
            )

            messagebox.showinfo(
                "Saved",
                "Schedule saved to config.yaml."
            )

        except Exception as error:

            messagebox.showerror(
                "Configuration Error",
                str(error)
            )

    # --------------------------------
    # LOAD CONFIGURATION
    # --------------------------------

    def load_config(self):

        try:

            with open(
                "config.yaml",
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read()

        except FileNotFoundError:

            content = "No saved schedules yet."

        self.config_preview.config(
            state="normal"
        )

        self.config_preview.delete(
            "1.0",
            "end"
        )

        self.config_preview.insert(
            "1.0",
            content
        )

        self.config_preview.config(
            state="disabled"
        )

    # --------------------------------
    # START SCHEDULER
    # --------------------------------

    def start_schedule(self):

        try:

            if (
                self.scheduler is not None
                and self.scheduler.running
            ):

                messagebox.showinfo(
                    "Scheduler",
                    "Scheduler is already running."
                )

                return

            self.scheduler = start_scheduler()

            self.status.config(
                text="Status: Scheduler is running"
            )

            messagebox.showinfo(
                "Scheduler Started",
                "Scheduler started successfully. "
                "Keep the application open."
            )

        except Exception as error:

            messagebox.showerror(
                "Scheduler Error",
                str(error)
            )

    # --------------------------------
    # CLOSE APPLICATION
    # --------------------------------

    def close(self):

        if (
            self.scheduler is not None
            and self.scheduler.running
        ):

            self.scheduler.shutdown(
                wait=False
            )

        self.root.destroy()


# --------------------------------
# MAIN
# --------------------------------

if __name__ == "__main__":

    create_database()

    root = tk.Tk()

    app = SchedulingApp(root)

    root.protocol(
        "WM_DELETE_WINDOW",
        app.close
    )

    root.mainloop()