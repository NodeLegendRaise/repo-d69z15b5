"""Input validation utility functions."""

import re
from typing import Any, Optional


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    if not isinstance(email, str):
        raise TypeError("Input must be a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    if not isinstance(url, str):
        raise TypeError("Input must be a string")
    pattern = r"^https?://[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})(?:/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ip(ip: str) -> bool:
    """Validate an IPv4 address format."""
    if not isinstance(ip, str):
        raise TypeError("Input must be a string")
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
    """Validate a phone number format (US format)."""
    if not isinstance(phone, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[\s\-\(\)\.]", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r"^\d{10}$", cleaned))


def is_strong_password(password: str, min_length: int = 8) -> bool:
    """Check if a password meets strength requirements."""
    if not isinstance(password, str):
        raise TypeError("Input must be a string")
    if len(password) < min_length:
        return False
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)
    return all([has_upper, has_lower, has_digit, has_special])


def sanitize_input(text: str) -> str:
    """Sanitize input by removing potentially dangerous characters."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    dangerous_chars = ["<", ">", "&", '"', "'", "/"]
    result = text
    for char in dangerous_chars:
        result = result.replace(char, "")
    return result.strip()


def validate_range(
    value: Any, min_val: Optional[float] = None, max_val: Optional[float] = None
) -> bool:
    """Validate that a numeric value is within a range."""
    try:
        num = float(value)
    except (TypeError, ValueError):
        return False
    if min_val is not None and num < min_val:
        return False
    if max_val is not None and num > max_val:
        return False
    return True
