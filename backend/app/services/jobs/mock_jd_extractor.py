import re

from app.schemas.job import JobRequirementExtraction
from app.services.matching.skill_normalizer import (
    SKILL_ALIASES,
    normalize_skill,
)


PREFERRED_MARKERS = [
    "preferred",
    "nice to have",
    "good to have",
    "optional",
    "preferred skills",
    "preferred qualifications",
]


REQUIRED_MARKERS = [
    "required",
    "must have",
    "must-have",
    "mandatory",
    "required skills",
    "requirements",
]


def _skill_is_present(
    text: str,
    alias: str,
) -> bool:
    """
    Check whether a skill alias appears in the text.

    Word boundaries are used where possible so short aliases
    such as AI, ML, JS, TS, and SQL do not match unrelated words.
    """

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


def _extract_experience(
    text: str,
) -> float | None:
    match = re.search(
        r"(\d+(?:\.\d+)?)\+?\s*(?:years?|yrs?)",
        text,
        flags=re.IGNORECASE,
    )

    if not match:
        return None

    return float(
        match.group(1)
    )


def _extract_role(
    text: str,
) -> str | None:
    patterns = [
        r"hiring\s+(?:a|an)\s+([A-Za-z0-9 /&+\-]+?)(?:\.|,|\n)",
        r"position\s*:\s*([A-Za-z0-9 /&+\-]+?)(?:\.|,|\n)",
        r"role\s*:\s*([A-Za-z0-9 /&+\-]+?)(?:\.|,|\n)",
    ]

    for pattern in patterns:
        match = re.search(
            pattern,
            text,
            flags=re.IGNORECASE,
        )

        if match:
            return match.group(1).strip()

    return None


def _split_sentences(
    text: str,
) -> list[str]:
    """
    Split JD text into logical sections/sentences.
    """

    parts = re.split(
        r"(?<=[.!?])\s+|\n+",
        text,
    )

    return [
        part.strip()
        for part in parts
        if part.strip()
    ]


def _classify_skill(
    alias: str,
    sentences: list[str],
) -> str:
    """
    Determine whether a detected skill is required
    or preferred based on the sentence containing it.
    """

    for sentence in sentences:
        if not _skill_is_present(
            sentence,
            alias,
        ):
            continue

        sentence_lower = sentence.lower()

        if any(
            marker in sentence_lower
            for marker in PREFERRED_MARKERS
        ):
            return "preferred"

        if any(
            marker in sentence_lower
            for marker in REQUIRED_MARKERS
        ):
            return "required"

    # Default to required when the skill is mentioned
    # without an explicit preferred marker.
    return "required"


def _extract_skills(
    job_description: str,
) -> tuple[list[str], list[str]]:
    """
    Detect skill aliases from the JD and convert
    them to canonical skill names.
    """

    sentences = _split_sentences(
        job_description
    )

    required_skills: list[str] = []
    preferred_skills: list[str] = []

    seen_alias_groups: set[
        tuple[str, str]
    ] = set()

    for alias in SKILL_ALIASES:
        if not _skill_is_present(
            job_description,
            alias,
        ):
            continue

        canonical_skill = normalize_skill(
            alias
        )

        classification = _classify_skill(
            alias,
            sentences,
        )

        key = (
            canonical_skill.lower(),
            classification,
        )

        if key in seen_alias_groups:
            continue

        seen_alias_groups.add(
            key
        )

        if classification == "preferred":
            preferred_skills.append(
                canonical_skill
            )
        else:
            required_skills.append(
                canonical_skill
            )

    # If a skill was explicitly preferred,
    # don't also report it as required.
    preferred_lookup = {
        skill.lower()
        for skill in preferred_skills
    }

    required_skills = [
        skill
        for skill in required_skills
        if skill.lower()
        not in preferred_lookup
    ]

    return (
        required_skills,
        preferred_skills,
    )


def _extract_education(
    sentences: list[str],
) -> list[str]:
    education_requirements: list[str] = []

    education_keywords = [
        "bachelor",
        "master",
        "degree",
        "b.tech",
        "btech",
        "m.tech",
        "mtech",
        "phd",
    ]

    for sentence in sentences:
        sentence_lower = sentence.lower()

        if any(
            keyword in sentence_lower
            for keyword in education_keywords
        ):
            education_requirements.append(
                sentence
            )

    return education_requirements


def _extract_responsibilities(
    sentences: list[str],
) -> list[str]:
    responsibilities: list[str] = []

    responsibility_markers = [
        "responsibilities include",
        "responsible for",
        "you will",
        "duties include",
    ]

    for sentence in sentences:
        sentence_lower = sentence.lower()

        if any(
            marker in sentence_lower
            for marker in responsibility_markers
        ):
            responsibilities.append(
                sentence
            )

    return responsibilities


def _extract_keywords(
    text: str,
) -> list[str]:
    keyword_candidates = [
        "ETL",
        "Data Engineering",
        "Cloud",
        "Data Platform",
        "Backend",
        "Frontend",
        "Distributed Systems",
        "Machine Learning",
        "Artificial Intelligence",
    ]

    text_lower = text.lower()

    return [
        keyword
        for keyword in keyword_candidates
        if keyword.lower() in text_lower
    ]


def mock_extract_job_requirements(
    job_description: str,
) -> JobRequirementExtraction:
    sentences = _split_sentences(
        job_description
    )

    (
        required_skills,
        preferred_skills,
    ) = _extract_skills(
        job_description
    )

    return JobRequirementExtraction(
        role=_extract_role(
            job_description
        ),
        required_skills=required_skills,
        preferred_skills=preferred_skills,
        minimum_experience=_extract_experience(
            job_description
        ),
        education_requirements=_extract_education(
            sentences
        ),
        responsibilities=_extract_responsibilities(
            sentences
        ),
        keywords=_extract_keywords(
            job_description
        ),
    )