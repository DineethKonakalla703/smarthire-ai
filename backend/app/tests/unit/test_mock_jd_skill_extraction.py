from app.services.jobs.mock_jd_extractor import (
    mock_extract_job_requirements,
)


def test_mock_jd_extracts_skill_aliases():
    job_description = """
    We are hiring a Data Engineer.
    Required skills include Python, Postgres,
    Amazon Web Services and PySpark.
    K8s and Docker are preferred.
    Minimum 3 years experience is required.
    """

    result = mock_extract_job_requirements(
        job_description
    )

    assert "Python" in result.required_skills
    assert "PostgreSQL" in result.required_skills
    assert "AWS" in result.required_skills
    assert "Spark" in result.required_skills

    assert "Kubernetes" in result.preferred_skills
    assert "Docker" in result.preferred_skills

    assert result.minimum_experience == 3.0