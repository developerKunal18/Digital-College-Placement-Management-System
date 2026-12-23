# Digital College Placement Management System

A Python-based application designed to manage college
placement activities, student profiles, company records,
job opportunities, applications, and interview rounds.

## Features

- Manage student records.
- Manage recruiting companies.
- Create job opportunities.
- Set minimum CGPA requirements.
- Track job application deadlines.
- Register students for job opportunities.
- Prevent duplicate applications.
- Check student eligibility.
- Manage application statuses.
- Record interview rounds and feedback.
- Track selected and rejected students.
- Generate placement summaries.
- Export CSV reports.

## Technologies Used

- Python 3
- JSON
- CSV
- UUID
- DateTime
- File Handling

## Project Structure

- main.py
- storage.py
- validators.py
- student_manager.py
- company_manager.py
- placement_manager.py
- report_manager.py
- data/
- reports/
- requirements.txt
- .gitignore
- README.md

## Installation

Create a virtual environment:

    python -m venv venv

Activate on Windows:

    venv\Scripts\activate

Activate on Linux/macOS:

    source venv/bin/activate

Install requirements:

    pip install -r requirements.txt

## Run Application

    python main.py

## Application Workflow

1. Add student records.
2. Add recruiting companies.
3. Create job opportunities.
4. Set eligibility requirements.
5. Students apply using their student IDs.
6. The system checks CGPA eligibility.
7. Track application progress.
8. Add interview rounds and feedback.
9. Update selection status.
10. Generate placement reports.

## Application Status

- Applied
- Shortlisted
- Interview
- Selected
- Rejected

## Reports

Generated reports are saved inside the reports directory:

- students_report.csv
- companies_report.csv
- jobs_report.csv
- applications_report.csv

## Data Storage

All application data is stored locally in JSON files.

The data folder is excluded from Git to protect student
and company information.

## Important Notes

- This is a command-line learning application.
- CGPA eligibility is checked against the job requirement.
- Salary is stored as an annual numeric amount in INR.
- It does not connect to external recruitment platforms.
- It does not send actual applications to companies.
- It does not provide authentication or role-based access.

## Future Improvements

- Add student and administrator login.
- Build a Django web application.
- Add placement dashboard.
- Add PDF placement reports.
- Add interview scheduling.
- Add email notifications.
- Add department-wise placement analytics.
- Add company-wise salary statistics.
