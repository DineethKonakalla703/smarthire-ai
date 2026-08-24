from app.services.resume.experience_extractor import (
    extract_total_experience_years,
)


def test_extract_total_experience():
    text = (
        "Data Engineer with "
        "4+ years of experience."
    )

    result = (
        extract_total_experience_years(
            text
        )
    )

    assert result == 4.0


def test_missing_experience():
    text = (
        "Data Engineer skilled in "
        "Python and AWS."
    )

    result = (
        extract_total_experience_years(
            text
        )
    )

    assert result is None