import re
from email_validator import validate_email, EmailNotValidError


def validate_registration(username, email, password):
    errors = []

    username = username.strip()
    email = email.strip()

    if not re.fullmatch(r"[A-Za-z0-9_]{3,20}", username):
        errors.append(
            "Username must be 3–20 characters and contain only letters, numbers or underscores."
        )

    try:
        validate_email(email, check_deliverability=False)
    except EmailNotValidError:
        errors.append("Enter a valid email address.")

    if len(password) < 8:
        errors.append("Password must contain at least 8 characters.")

    if not re.search(r"[A-Z]", password):
        errors.append("Password must contain an uppercase letter.")

    if not re.search(r"[a-z]", password):
        errors.append("Password must contain a lowercase letter.")

    if not re.search(r"\d", password):
        errors.append("Password must contain a number.")

    if not re.search(r"[^A-Za-z0-9]", password):
        errors.append("Password must contain a special character.")

    return errors
