import re


EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

PHONE_PATTERN = re.compile(
    r"(?:\+?\d{1,3}[-.\s]?)?"
    r"(?:\(?\d{3}\)?[-.\s]?)?"
    r"\d{3}[-.\s]?\d{4}"
)


def extract_email(text: str) -> str | None:
    match = EMAIL_PATTERN.search(text)

    if not match:
        return None

    return match.group(0)


def extract_phone(text: str) -> str | None:
    match = PHONE_PATTERN.search(text)

    if not match:
        return None

    return match.group(0).strip()