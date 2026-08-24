import re

from app.schemas.resume_extraction import (
    EducationItem,
    ProjectItem,
    ResumeExtraction,
    WorkExperience,
)
from app.services.matching.skill_normalizer import (
    SKILL_ALIASES,
    normalize_skills,
)
from app.services.resume.contact_extractor import (
    extract_email,
    extract_phone,
)


def _skill_is_present(
    text: str,
    alias: str,
) -> bool:
    pattern = (
        r"(?<![A-Za-z0-9])"
        + re.escape(alias)
        + r"(?![A-Za-z0-9])"
    )

    return (
        re.search(
            pattern,
            text,
            flags=re.IGNORECASE,
        )
        is not None
    )


def _extract_skills(
    text: str,
) -> list[str]:
    detected: list[str] = []

    for alias in SKILL_ALIASES:
        if _skill_is_present(
            text,
            alias,
        ):
            detected.append(
                alias
            )

    return normalize_skills(
        detected
    )


def _extract_name(
    text: str,
) -> str | None:
    """
    Use the first reasonable non-empty line
    as the candidate name.
    """

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    for line in lines[:5]:
        line_lower = line.lower()

        if "resume" in line_lower:
            continue

        if "curriculum vitae" in line_lower:
            continue

        if "@" in line:
            continue

        if any(
            char.isdigit()
            for char in line
        ):
            continue

        words = line.split()

        if 1 < len(words) <= 5:
            return line

    return None


def _extract_education(
    text: str,
) -> list[EducationItem]:
    education: list[EducationItem] = []

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    education_keywords = [
        "bachelor",
        "b.tech",
        "btech",
        "master",
        "m.tech",
        "mtech",
        "degree",
        "university",
        "college",
        "institute",
        "phd",
    ]

    for line in lines:
        line_lower = line.lower()

        if any(
            keyword in line_lower
            for keyword in education_keywords
        ):
            education.append(
                EducationItem(
                    institution=None,
                    degree=line,
                    field_of_study=None,
                    start_date=None,
                    end_date=None,
                )
            )

    return education


def _extract_projects(
    text: str,
) -> list[ProjectItem]:
    """
    Basic local project extraction.

    The full LLM implementation will provide
    richer project information when enabled.
    """

    project_keywords = [
        "project",
        "projects",
    ]

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    projects: list[ProjectItem] = []

    for index, line in enumerate(lines):
        line_lower = line.lower()

        if not any(
            keyword in line_lower
            for keyword in project_keywords
        ):
            continue

        nearby_text = " ".join(
            lines[index:index + 4]
        )

        technologies = _extract_skills(
            nearby_text
        )

        projects.append(
            ProjectItem(
                name=line,
                description=nearby_text,
                technologies=technologies,
            )
        )

    return projects


def mock_extract_resume_structure(
    resume_text: str,
) -> ResumeExtraction:
    """
    Deterministic local resume extraction.

    This is used while LLM_MODE=mock.
    """

    skills = _extract_skills(
        resume_text
    )

    education = _extract_education(
        resume_text
    )

    projects = _extract_projects(
        resume_text
    )

    return ResumeExtraction(
        name=_extract_name(
            resume_text
        ),
        email=extract_email(
            resume_text
        ),
        phone=extract_phone(
            resume_text
        ),
        skills=skills,
        experience=[],
        education=education,
        projects=projects,
        certifications=[],
    )