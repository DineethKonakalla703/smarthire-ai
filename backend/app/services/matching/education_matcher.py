import re


def _normalize_education_text(
    text: str,
) -> str:
    text = text.lower()

    text = re.sub(
        r"[^a-z0-9\s]",
        " ",
        text,
    )

    text = re.sub(
        r"\s+",
        " ",
        text,
    )

    return text.strip()


def calculate_education_score(
    education_requirements: list[str],
    candidate_education: list[str],
) -> float:
    """
    Calculate a simple deterministic education score.

    If the job has no education requirements,
    the candidate is not penalized.
    """

    if not education_requirements:
        return 100.0

    if not candidate_education:
        return 0.0

    normalized_candidate = " ".join(
        _normalize_education_text(item)
        for item in candidate_education
    )

    matched_requirements = 0

    for requirement in education_requirements:
        normalized_requirement = (
            _normalize_education_text(
                requirement
            )
        )

        requirement_tokens = {
            token
            for token
            in normalized_requirement.split()
            if len(token) >= 3
        }

        if not requirement_tokens:
            continue

        candidate_tokens = set(
            normalized_candidate.split()
        )

        overlap = (
            requirement_tokens
            & candidate_tokens
        )

        overlap_ratio = (
            len(overlap)
            / len(requirement_tokens)
        )

        if overlap_ratio >= 0.40:
            matched_requirements += 1

    score = (
        matched_requirements
        / len(education_requirements)
    ) * 100

    return round(
        score,
        2,
    )