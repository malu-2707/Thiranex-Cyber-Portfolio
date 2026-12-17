
import re
import secrets
import string


COMMON_PASSWORDS = {
    "password", "password123", "12345678",
    "qwerty123", "admin123", "welcome123",
    "iloveyou", "abc123"
}


def analyze_password(password):
    if not password:
        return {
            "score": 0,
            "strength": "Very Weak",
            "checks": [],
            "suggestions": ["Enter a password to analyze."]
        }

    checks = [
        {
            "name": "At least 8 characters",
            "passed": len(password) >= 8
        },
        {
            "name": "At least 12 characters",
            "passed": len(password) >= 12
        },
        {
            "name": "Contains uppercase letters",
            "passed": bool(re.search(r"[A-Z]", password))
        },
        {
            "name": "Contains lowercase letters",
            "passed": bool(re.search(r"[a-z]", password))
        },
        {
            "name": "Contains numbers",
            "passed": bool(re.search(r"\d", password))
        },
        {
            "name": "Contains special characters",
            "passed": bool(re.search(r"[^A-Za-z0-9]", password))
        }
    ]

    score = sum(check["passed"] for check in checks)

    if password.lower() in COMMON_PASSWORDS:
        score = 0

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    suggestions = [
        check["name"]
        for check in checks
        if not check["passed"]
    ]

    if password.lower() in COMMON_PASSWORDS:
        suggestions.append("Avoid commonly used passwords.")

    return {
        "score": score,
        "strength": strength,
        "checks": checks,
        "suggestions": suggestions
    }


def generate_password(length=16):
    if not 12 <= length <= 64:
        raise ValueError("Password length must be between 12 and 64.")

    characters = (
        string.ascii_letters
        + string.digits
        + "!@#$%^&*()-_=+"
    )

    while True:
        password = "".join(
            secrets.choice(characters)
            for _ in range(length)
        )

        if (
            any(c.islower() for c in password)
            and any(c.isupper() for c in password)
            and any(c.isdigit() for c in password)
            and any(c in "!@#$%^&*()-_=+" for c in password)
        ):
            return password
