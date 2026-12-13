import logging
import yaml

from apscheduler.schedulers.background import BackgroundScheduler

from report_generator import generate_report


CONFIG_FILE = "config.yaml"


def run_scheduled_report(report):

    name = report.get(
        "name",
        "Scheduled_Report"
    )

    query = report.get(
        "query",
        ""
    )

    logging.info(
        "Scheduled report started: %s",
        name
    )

    success = generate_report(
        query,
        name
    )

    if success:

        logging.info(
            "Scheduled report completed: %s",
            name
        )

    else:

        logging.error(
            "Scheduled report failed: %s",
            name
        )


def start_scheduler():

    # Read YAML configuration
    with open(
        CONFIG_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        config = yaml.safe_load(file) or {}

    schedules = config.get(
        "schedules",
        []
    )

    if not schedules:

        raise ValueError(
            "No schedules found. Save a schedule first."
        )

    scheduler = BackgroundScheduler()

    jobs_added = 0

    for report in schedules:

        if not report.get("enabled", True):
            continue

        frequency = str(
            report.get("frequency", "daily")
        ).lower()

        time_value = str(
            report.get("time", "09:00")
        )

        hour_text, minute_text = time_value.split(":")

        hour = int(hour_text)
        minute = int(minute_text)

        if not 0 <= hour <= 23 or not 0 <= minute <= 59:
            raise ValueError("Invalid schedule time.")

        job_options = {
            "trigger": "cron",
            "hour": hour,
            "minute": minute,
            "id": str(
                report.get("name", f"report_{jobs_added}")
            ),
            "replace_existing": True,
            "args": [report]
        }

        # Daily schedule
        if frequency == "daily":

            scheduler.add_job(
                run_scheduled_report,
                **job_options
            )

        # Weekly schedule
        elif frequency == "weekly":

            day = str(
                report.get("day", "mon")
            ).lower()

            if day not in [
                "mon", "tue", "wed", "thu",
                "fri", "sat", "sun"
            ]:
                raise ValueError("Invalid weekday.")

            scheduler.add_job(
                run_scheduled_report,
                day_of_week=day,
                **job_options
            )

        # Monthly schedule
        elif frequency == "monthly":

            day = int(
                report.get("day", 1)
            )

            if not 1 <= day <= 28:
                raise ValueError(
                    "Monthly day must be between 1 and 28."
                )

            scheduler.add_job(
                run_scheduled_report,
                day=day,
                **job_options
            )

        else:

            raise ValueError(
                f"Unsupported frequency: {frequency}"
            )

        jobs_added += 1

    if jobs_added == 0:

        scheduler.shutdown(wait=False)

        raise ValueError(
            "No enabled schedules found."
        )

    scheduler.start()

    logging.info(
        "Scheduler started with %s jobs.",
        jobs_added
    )

    return scheduler