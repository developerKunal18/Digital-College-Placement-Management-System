from uuid import uuid4

from storage import load_data, save_data
from validators import validate_text, validate_email

COMPANY_FILE = "companies.json"


def get_companies():
    return load_data(COMPANY_FILE)


def find_company(company_id):
    for company in get_companies():

        if company["company_id"] == company_id.upper():
            return company

    return None


def add_company(name, industry, location, contact_email):
    companies = get_companies()

    contact_email = validate_email(contact_email)

    if any(c["contact_email"] == contact_email for c in companies):
        raise ValueError("Company email already exists.")

    company = {
        "company_id": "COM" + str(uuid4())[:6].upper(),
        "name": validate_text(name, "Company name"),
        "industry": validate_text(industry, "Industry"),
        "location": validate_text(location, "Location"),
        "contact_email": contact_email,
        "active": True
    }

    companies.append(company)
    save_data(COMPANY_FILE, companies)

    return company


def deactivate_company(company_id):
    companies = get_companies()

    for company in companies:

        if company["company_id"] == company_id.upper():
            company["active"] = False
            save_data(COMPANY_FILE, companies)
            return company

    raise ValueError("Company not found.")
