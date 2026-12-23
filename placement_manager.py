from uuid import uuid4

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_salary,
    validate_date,
    validate_status
)

from student_manager import find_student
from company_manager import find_company

JOB_FILE = "jobs.json"
APPLICATION_FILE = "applications.json"

APPLICATION_STATUSES = [
    "Applied",
    "Shortlisted",
    "Interview",
    "Selected",
    "Rejected"
]


def get_jobs():
    return load_data(JOB_FILE)


def get_applications():
    return load_data(APPLICATION_FILE)


def find_job(job_id):
    for job in get_jobs():

        if job["job_id"] == job_id.upper():
            return job

    return None


def add_job(company_id, title, description,
            minimum_cgpa, salary, deadline):

    company = find_company(company_id)

    if not company:
        raise ValueError("Company not found.")

    if not company["active"]:
        raise ValueError("Inactive company cannot create jobs.")

    from validators import validate_cgpa

    jobs = get_jobs()

    job = {
        "job_id": "JOB" + str(uuid4())[:6].upper(),
        "company_id": company_id.upper(),
        "title": validate_text(title, "Job title"),
        "description": validate_text(description, "Description"),
        "minimum_cgpa": validate_cgpa(minimum_cgpa),
        "salary": validate_salary(salary),
        "deadline": validate_date(deadline).isoformat(),
        "status": "Open"
    }

    jobs.append(job)
    save_data(JOB_FILE, jobs)

    return job


def update_job_status(job_id, status):
    jobs = get_jobs()

    status = validate_status(status, ["Open", "Closed"])

    for job in jobs:

        if job["job_id"] == job_id.upper():
            job["status"] = status
            save_data(JOB_FILE, jobs)
            return job

    raise ValueError("Job not found.")


def apply_for_job(student_id, job_id):
    student = find_student(student_id)
    job = find_job(job_id)

    if not student:
        raise ValueError("Student not found.")

    if not student["active"]:
        raise ValueError("Inactive student cannot apply.")

    if not job:
        raise ValueError("Job not found.")

    if job["status"] != "Open":
        raise ValueError("This job is closed.")

    from datetime import date

    if job["deadline"] < date.today().isoformat():
        raise ValueError("Application deadline has passed.")

    if student["cgpa"] < job["minimum_cgpa"]:
        raise ValueError("Student does not meet the CGPA requirement.")

    applications = get_applications()

    duplicate = any(
        a["student_id"] == student_id.upper()
        and a["job_id"] == job_id.upper()
        for a in applications
    )

    if duplicate:
        raise ValueError("Student has already applied for this job.")

    application = {
        "application_id": "APP" + str(uuid4())[:6].upper(),
        "student_id": student_id.upper(),
        "job_id": job_id.upper(),
        "application_date": date.today().isoformat(),
        "status": "Applied",
        "interview_rounds": [],
        "feedback": ""
    }

    applications.append(application)
    save_data(APPLICATION_FILE, applications)

    return application


def find_application(application_id):
    for application in get_applications():

        if application["application_id"] == application_id.upper():
            return application

    return None


def update_application_status(application_id, status):
    applications = get_applications()

    status = validate_status(status, APPLICATION_STATUSES)

    for application in applications:

        if application["application_id"] != application_id.upper():
            continue

        if application["status"] in ["Selected", "Rejected"]:
            raise ValueError("Finalized applications cannot be changed.")

        application["status"] = status

        save_data(APPLICATION_FILE, applications)
        return application

    raise ValueError("Application not found.")


def add_interview_round(application_id, round_name,
                        interview_date, feedback):

    applications = get_applications()

    for application in applications:

        if application["application_id"] != application_id.upper():
            continue

        if application["status"] in ["Selected", "Rejected"]:
            raise ValueError("Cannot add rounds to finalized applications.")

        interview_round = {
            "round_id": "RND" + str(uuid4())[:6].upper(),
            "round_name": validate_text(round_name, "Round name"),
            "interview_date": validate_date(interview_date).isoformat(),
            "feedback": validate_text(feedback, "Feedback")
        }

        application["interview_rounds"].append(interview_round)

        application["status"] = "Interview"

        save_data(APPLICATION_FILE, applications)

        return interview_round

    raise ValueError("Application not found.")


def update_feedback(application_id, feedback):
    applications = get_applications()

    for application in applications:

        if application["application_id"] == application_id.upper():
            application["feedback"] = feedback.strip()

            save_data(APPLICATION_FILE, applications)
            return application

    raise ValueError("Application not found.")


def get_student_applications(student_id):
    return [
        application for application in get_applications()
        if application["student_id"] == student_id.upper()
    ]


def get_job_applications(job_id):
    return [
        application for application in get_applications()
        if application["job_id"] == job_id.upper()
    ]


def get_placement_summary():
    applications = get_applications()

    return {
        "total_applications": len(applications),
        "applied": sum(1 for a in applications if a["status"] == "Applied"),
        "shortlisted": sum(
            1 for a in applications if a["status"] == "Shortlisted"
        ),
        "interview": sum(
            1 for a in applications if a["status"] == "Interview"
        ),
        "selected": sum(
            1 for a in applications if a["status"] == "Selected"
        ),
        "rejected": sum(
            1 for a in applications if a["status"] == "Rejected"
        )
    }
