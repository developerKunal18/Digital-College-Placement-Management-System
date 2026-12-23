import csv
from pathlib import Path

from student_manager import get_students
from company_manager import get_companies
from placement_manager import get_jobs, get_applications

REPORT_DIR = Path(__file__).resolve().parent / "reports"
REPORT_DIR.mkdir(exist_ok=True)


def export_students():
    path = REPORT_DIR / "students_report.csv"

    fields = [
        "student_id",
        "name",
        "roll_number",
        "department",
        "email",
        "cgpa",
        "active"
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(get_students())

    return path


def export_companies():
    path = REPORT_DIR / "companies_report.csv"

    fields = [
        "company_id",
        "name",
        "industry",
        "location",
        "contact_email",
        "active"
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(get_companies())

    return path


def export_jobs():
    path = REPORT_DIR / "jobs_report.csv"

    fields = [
        "job_id",
        "company_id",
        "title",
        "description",
        "minimum_cgpa",
        "salary",
        "deadline",
        "status"
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(get_jobs())

    return path


def export_applications():
    path = REPORT_DIR / "applications_report.csv"

    fields = [
        "application_id",
        "student_id",
        "job_id",
        "application_date",
        "status",
        "feedback"
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for application in get_applications():
            row = {
                key: application.get(key, "")
                for key in fields
            }

            writer.writerow(row)

    return path
