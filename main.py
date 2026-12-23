from student_manager import (
    add_student,
    get_students,
    update_student,
    deactivate_student,
    find_student
)

from company_manager import (
    add_company,
    get_companies,
    deactivate_company
)

from placement_manager import (
    add_job,
    get_jobs,
    apply_for_job,
    update_job_status,
    update_application_status,
    add_interview_round,
    update_feedback,
    get_applications,
    get_student_applications,
    get_job_applications,
    get_placement_summary
)

from report_manager import (
    export_students,
    export_companies,
    export_jobs,
    export_applications
)


def line():
    print("-" * 65)


def show_students():
    students = get_students()

    if not students:
        print("No students found.")
        return

    for student in students:
        line()
        print("Student ID :", student["student_id"])
        print("Name       :", student["name"])
        print("Roll No    :", student["roll_number"])
        print("Department :", student["department"])
        print("Email      :", student["email"])
        print("CGPA       :", student["cgpa"])
        print("Active     :", student["active"])


def show_companies():
    companies = get_companies()

    if not companies:
        print("No companies found.")
        return

    for company in companies:
        line()
        print("Company ID :", company["company_id"])
        print("Name       :", company["name"])
        print("Industry   :", company["industry"])
        print("Location   :", company["location"])
        print("Email      :", company["contact_email"])
        print("Active     :", company["active"])


def show_jobs():
    jobs = get_jobs()

    if not jobs:
        print("No jobs found.")
        return

    for job in jobs:
        line()
        print("Job ID       :", job["job_id"])
        print("Company ID   :", job["company_id"])
        print("Title        :", job["title"])
        print("Description  :", job["description"])
        print("Minimum CGPA :", job["minimum_cgpa"])
        print("Salary       :", job["salary"])
        print("Deadline     :", job["deadline"])
        print("Status       :", job["status"])


def show_applications(applications):
    if not applications:
        print("No applications found.")
        return

    for application in applications:
        line()
        print("Application ID:", application["application_id"])
        print("Student ID    :", application["student_id"])
        print("Job ID        :", application["job_id"])
        print("Date          :", application["application_date"])
        print("Status        :", application["status"])
        print("Feedback      :", application["feedback"])

        for round_data in application["interview_rounds"]:
            print(
                f"  {round_data['round_name']} | "
                f"{round_data['interview_date']} | "
                f"{round_data['feedback']}"
            )


def main():

    while True:

        print("\n" + "=" * 65)
        print("       DIGITAL COLLEGE PLACEMENT MANAGEMENT SYSTEM")
        print("=" * 65)

        print("""
1. Add Student
2. View Students
3. Update Student
4. Deactivate Student

5. Add Company
6. View Companies
7. Deactivate Company

8. Add Job Opportunity
9. View Job Opportunities
10. Change Job Status

11. Apply for Job
12. View All Applications
13. Update Application Status
14. Add Interview Round
15. Update Application Feedback
16. View Student Applications
17. View Job Applications

18. Placement Summary

19. Export Student Report
20. Export Company Report
21. Export Job Report
22. Export Application Report

0. Exit
""")

        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":

                student = add_student(
                    input("Student name: "),
                    input("Roll number: "),
                    input("Department: "),
                    input("Email: "),
                    input("CGPA: ")
                )

                print("Student added successfully!")
                print("Student ID:", student["student_id"])

            elif choice == "2":
                show_students()

            elif choice == "3":

                student_id = input("Student ID: ").upper()

                if not find_student(student_id):
                    raise ValueError("Student not found.")

                print("Leave blank to keep existing value.")

                student = update_student(
                    student_id,
                    name=input("New name: ") or None,
                    department=input("New department: ") or None,
                    email=input("New email: ") or None,
                    cgpa=input("New CGPA: ") or None
                )

                print("Student updated:", student["name"])

            elif choice == "4":

                deactivate_student(input("Student ID: "))
                print("Student deactivated.")

            elif choice == "5":

                company = add_company(
                    input("Company name: "),
                    input("Industry: "),
                    input("Location: "),
                    input("Contact email: ")
                )

                print("Company added!")
                print("Company ID:", company["company_id"])

            elif choice == "6":
                show_companies()

            elif choice == "7":

                deactivate_company(input("Company ID: "))
                print("Company deactivated.")

            elif choice == "8":

                job = add_job(
                    input("Company ID: "),
                    input("Job title: "),
                    input("Description: "),
                    input("Minimum CGPA: "),
                    input("Annual salary in INR: "),
                    input("Application deadline (YYYY-MM-DD): ")
                )

                print("Job created successfully!")
                print("Job ID:", job["job_id"])

            elif choice == "9":
                show_jobs()

            elif choice == "10":

                job = update_job_status(
                    input("Job ID: "),
                    input("New status (Open/Closed): ")
                )

                print("Job status updated:", job["status"])

            elif choice == "11":

                application = apply_for_job(
                    input("Student ID: "),
                    input("Job ID: ")
                )

                print("Application submitted!")
                print("Application ID:", application["application_id"])

            elif choice == "12":
                show_applications(get_applications())

            elif choice == "13":

                application = update_application_status(
                    input("Application ID: "),
                    input(
                        "Status (Applied/Shortlisted/Interview/"
                        "Selected/Rejected): "
                    )
                )

                print("Application updated:", application["status"])

            elif choice == "14":

                interview = add_interview_round(
                    input("Application ID: "),
                    input("Round name: "),
                    input("Interview date (YYYY-MM-DD): "),
                    input("Feedback: ")
                )

                print("Interview round added:", interview["round_id"])

            elif choice == "15":

                update_feedback(
                    input("Application ID: "),
                    input("Feedback: ")
                )

                print("Feedback updated.")

            elif choice == "16":

                show_applications(
                    get_student_applications(input("Student ID: "))
                )

            elif choice == "17":

                show_applications(
                    get_job_applications(input("Job ID: "))
                )

            elif choice == "18":

                summary = get_placement_summary()

                line()

                for key, value in summary.items():
                    print(f"{key.replace('_', ' ').title()}: {value}")

                line()

            elif choice == "19":
                print("Report exported:", export_students())

            elif choice == "20":
                print("Report exported:", export_companies())

            elif choice == "21":
                print("Report exported:", export_jobs())

            elif choice == "22":
                print("Report exported:", export_applications())

            elif choice == "0":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice. Try again.")

        except (ValueError, KeyError) as error:
            print("Error:", error)

        except OSError as error:
            print("File operation failed:", error)


if __name__ == "__main__":
    main()
