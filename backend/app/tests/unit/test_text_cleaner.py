from app.services.resume.text_cleaner import clean_resume_text


def test_clean_resume_text():
    raw_text = """
    John Doe


    Python     Developer

    AWS
    """

    cleaned_text = clean_resume_text(raw_text)

    assert "Python Developer" in cleaned_text
    assert "\n\n\n" not in cleaned_text