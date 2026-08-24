from app.services.resume.mock_resume_extractor import (
    mock_extract_resume_structure,
)


def test_mock_resume_extracts_core_fields():
    text = """
    Sample Candidate

    Email: candidate@example.com
    Phone: +91 9876543210

    Skills
    Python
    Postgres
    Amazon Web Services
    PySpark
    Docker

    Bachelor of Technology in Computer Science

    Projects
    Cloud ETL Project
    Built pipelines with Python, AWS and Spark.
    """

    result = mock_extract_resume_structure(
        text
    )

    assert result.name == "Sample Candidate"

    assert (
        result.email
        == "candidate@example.com"
    )

    assert "Python" in result.skills
    assert "PostgreSQL" in result.skills
    assert "AWS" in result.skills
    assert "Spark" in result.skills
    assert "Docker" in result.skills