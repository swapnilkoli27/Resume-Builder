import re


def validate_email(email: str) -> bool:
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email.strip())) if email.strip() else True


def validate_phone(phone: str) -> bool:
    """Validate phone number — allows +, spaces, dashes, parentheses."""
    pattern = r'^[+\d][\d\s\-().]{6,19}$'
    return bool(re.match(pattern, phone.strip())) if phone.strip() else True


def validate_url(url: str) -> bool:
    """Validate URL format."""
    pattern = r'^(https?://)?(www\.)?[a-zA-Z0-9\-]+\.[a-zA-Z]{2,}(/.*)?$'
    return bool(re.match(pattern, url.strip())) if url.strip() else True


def validate_year(year: str) -> bool:
    """Validate a 4-digit year."""
    return bool(re.match(r'^\d{4}$', year.strip())) if year.strip() else True


def check_required_fields(data: dict) -> list[str]:
    """Return list of missing required fields."""
    missing = []
    personal = data.get("personal", {})
    if not personal.get("name", "").strip():
        missing.append("Full Name")
    if not personal.get("email", "").strip():
        missing.append("Email")
    return missing
