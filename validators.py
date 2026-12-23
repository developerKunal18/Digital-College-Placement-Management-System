from datetime import datetime


def validate_text(value, field_name):
    value = str(value).strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_email(email):
    email = email.strip().lower()

    if "@" not in email:
        raise ValueError("Invalid email address.")

    username, domain = email.rsplit("@", 1)

    if not username or "." not in domain:
        raise ValueError("Invalid email address.")

    return email


def validate_cgpa(value):
    try:
        cgpa = float(value)

        if not 0 <= cgpa <= 10:
            raise ValueError

        return cgpa

    except (ValueError, TypeError):
        raise ValueError("CGPA must be between 0 and 10.")


def validate_salary(value):
    try:
        salary = float(value)

        if salary < 0:
            raise ValueError

        return salary

    except (ValueError, TypeError):
        raise ValueError("Salary cannot be negative.")


def validate_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()

    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")


def validate_status(value, allowed_statuses):
    value = value.strip().title()

    if value not in allowed_statuses:
        raise ValueError(
            "Invalid status. Choose: " + ", ".join(allowed_statuses)
        )

    return value
