from uuid import uuid4

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_email,
    validate_cgpa
)

STUDENT_FILE = "students.json"


def get_students():
    return load_data(STUDENT_FILE)


def find_student(student_id):
    for student in get_students():
        if student["student_id"] == student_id.upper():
            return student

    return None


def add_student(name, roll_number, department, email, cgpa):
    students = get_students()

    roll_number = validate_text(roll_number, "Roll number").upper()
    email = validate_email(email)

    if any(s["roll_number"] == roll_number for s in students):
        raise ValueError("Roll number already exists.")

    if any(s["email"] == email for s in students):
        raise ValueError("Email already exists.")

    student = {
        "student_id": "STU" + str(uuid4())[:6].upper(),
        "name": validate_text(name, "Student name"),
        "roll_number": roll_number,
        "department": validate_text(department, "Department"),
        "email": email,
        "cgpa": validate_cgpa(cgpa),
        "active": True
    }

    students.append(student)
    save_data(STUDENT_FILE, students)

    return student


def update_student(student_id, name=None, department=None,
                   email=None, cgpa=None):

    students = get_students()
    student_id = student_id.upper()

    for student in students:

        if student["student_id"] != student_id:
            continue

        if name is not None:
            student["name"] = validate_text(name, "Student name")

        if department is not None:
            student["department"] = validate_text(
                department, "Department"
            )

        if email is not None:
            new_email = validate_email(email)

            if any(
                s["student_id"] != student_id
                and s["email"] == new_email
                for s in students
            ):
                raise ValueError("Email already exists.")

            student["email"] = new_email

        if cgpa is not None:
            student["cgpa"] = validate_cgpa(cgpa)

        save_data(STUDENT_FILE, students)
        return student

    raise ValueError("Student not found.")


def deactivate_student(student_id):
    students = get_students()

    for student in students:

        if student["student_id"] == student_id.upper():
            student["active"] = False
            save_data(STUDENT_FILE, students)
            return student

    raise ValueError("Student not found.")
