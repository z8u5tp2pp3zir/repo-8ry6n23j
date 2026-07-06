"""Input validation utilities."""

import re
from typing import Any


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))


def is_valid_ip(ip: str) -> bool:
    """Validate an IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Validate a phone number (US format)."""
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r"^\d{10}$", cleaned))


def is_strong_password(password: str) -> bool:
    """Check if a password meets strength requirements.

    Requirements:
    - At least 8 characters
    - Contains uppercase letter
    - Contains lowercase letter
    - Contains digit
    - Contains special character
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_date(date_str: str, fmt: str = "YYYY-MM-DD") -> bool:
    """Validate a date string against a format.

    Supported formats: YYYY-MM-DD, MM/DD/YYYY, DD-MM-YYYY
    """
    patterns = {
        "YYYY-MM-DD": r"^\d{4}-(\d{2})-(\d{2})$",
        "MM/DD/YYYY": r"^(\d{2})/(\d{2})/\d{4}$",
        "DD-MM-YYYY": r"^(\d{2})-(\d{2})-\d{4}$",
    }
    pattern = patterns.get(fmt)
    if not pattern:
        raise ValueError(f"Unsupported date format: {fmt}")
    match = re.match(pattern, date_str)
    if not match:
        return False
    if fmt == "YYYY-MM-DD":
        month, day = int(match.group(1)), int(match.group(2))
    elif fmt == "MM/DD/YYYY":
        month, day = int(match.group(1)), int(match.group(2))
    else:
        day, month = int(match.group(1)), int(match.group(2))
    return 1 <= month <= 12 and 1 <= day <= 31


def sanitize_input(value: Any) -> str:
    """Sanitize input by stripping HTML tags and trimming whitespace."""
    text = str(value).strip()
    return re.sub(r"<[^>]+>", "", text)
