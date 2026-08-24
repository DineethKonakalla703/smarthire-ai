from app.core.config import settings
from app.llm.client import client
from app.llm.prompts import (
    JOB_DESCRIPTION_EXTRACTION_SYSTEM_PROMPT,
)
from app.schemas.job import JobRequirementExtraction
from app.services.jobs.mock_jd_extractor import (
    mock_extract_job_requirements,
)
from app.services.matching.skill_normalizer import (
    normalize_skills,
)


class JobDescriptionExtractionError(Exception):
    """Raised when job description extraction fails."""

    pass


def _normalize_job_skills(
    structured_job: JobRequirementExtraction,
) -> JobRequirementExtraction:
    """
    Normalize required and preferred skills.

    Examples:
    Postgres -> PostgreSQL
    Amazon Web Services -> AWS
    PySpark -> Spark
    K8s -> Kubernetes
    """

    structured_job.required_skills = normalize_skills(
        structured_job.required_skills
    )

    structured_job.preferred_skills = normalize_skills(
        structured_job.preferred_skills
    )

    return structured_job


def extract_job_requirements(
    job_description: str,
) -> JobRequirementExtraction:
    """
    Convert raw job-description text into structured
    and normalized job requirements.
    """

    if not job_description:
        raise JobDescriptionExtractionError(
            "Job description cannot be empty."
        )

    if not job_description.strip():
        raise JobDescriptionExtractionError(
            "Job description cannot be empty."
        )

    # --------------------------------------------------
    # MOCK MODE
    # --------------------------------------------------

    if settings.llm_mode.lower() == "mock":
        structured_job = mock_extract_job_requirements(
            job_description
        )

        return _normalize_job_skills(
            structured_job
        )

    # --------------------------------------------------
    # OPENAI MODE
    # --------------------------------------------------

    try:
        response = client.responses.parse(
            model=settings.openai_model,
            input=[
                {
                    "role": "system",
                    "content": (
                        JOB_DESCRIPTION_EXTRACTION_SYSTEM_PROMPT
                    ),
                },
                {
                    "role": "user",
                    "content": job_description,
                },
            ],
            text_format=JobRequirementExtraction,
        )

        structured_job = response.output_parsed

        if structured_job is None:
            raise JobDescriptionExtractionError(
                "The AI model returned no structured job data."
            )

        return _normalize_job_skills(
            structured_job
        )

    except JobDescriptionExtractionError:
        raise

    except Exception as exc:
        raise JobDescriptionExtractionError(
            "Failed to extract structured job requirements."
        ) from exc