from app.schemas.resume_extraction import ResumeExtraction
from app.services.matching.skill_normalizer import normalize_skills
from app.services.resume.mock_resume_extractor import (
    mock_extract_resume_structure,
)


class ResumeExtractionError(Exception):
    """Raised when structured resume extraction fails."""
    pass


def extract_resume_structure(
    resume_text: str,
) -> ResumeExtraction:
    if not resume_text or not resume_text.strip():
        raise ResumeExtractionError(
            "Resume text cannot be empty."
        )

    structured_resume = mock_extract_resume_structure(
        resume_text
    )

    structured_resume.skills = normalize_skills(
        structured_resume.skills
    )

    return structured_resume