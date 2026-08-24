from app.services.jobs.mock_jd_extractor import (
    mock_extract_job_requirements,
)


def test_mock_job_extraction():
    text = """
    We are hiring a Senior Data Engineer.
    Python, SQL, Apache Spark and AWS are required.
    Minimum 3 years experience is required.
    Docker and Kubernetes are preferred.
    """

    result = mock_extract_job_requirements(
        text
    )

    assert result.role == "Senior Data Engineer"

    assert "Python" in result.required_skills
    assert "SQL" in result.required_skills
    assert "AWS" in result.required_skills

    assert "Docker" in result.preferred_skills
    assert "Kubernetes" in result.preferred_skills

    assert result.minimum_experience == 3.0