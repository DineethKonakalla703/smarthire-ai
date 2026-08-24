from app.services.resume.contact_extractor import (
    extract_email,
    extract_phone,
)


def test_extract_email():
    text = "Email: candidate@example.com"

    assert extract_email(text) == "candidate@example.com"


def test_extract_phone():
    text = "Phone: +91 9876543210"

    phone = extract_phone(text)

    assert phone is not None