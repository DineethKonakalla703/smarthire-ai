def calculate_experience_score(
    candidate_experience: float | None,
    minimum_experience: float | None,
) -> float:
    """
    Calculate experience compatibility on a 0-100 scale.

    If the job does not specify minimum experience,
    experience does not penalize the candidate.
    """

    if minimum_experience is None:
        return 100.0

    if minimum_experience <= 0:
        return 100.0

    if candidate_experience is None:
        return 0.0

    if candidate_experience < 0:
        return 0.0

    score = (
        candidate_experience
        / minimum_experience
    ) * 100

    return round(
        min(score, 100.0),
        2,
    )