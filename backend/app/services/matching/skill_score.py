def calculate_skill_score(
    required_coverage: float,
    preferred_coverage: float,
) -> float:
    """
    Calculate a deterministic skill score.

    Required skill coverage contributes 80%.
    Preferred skill coverage contributes 20%.
    """

    required_component = (
        required_coverage * 0.80
    )

    preferred_component = (
        preferred_coverage * 0.20
    )

    final_score = (
        required_component
        + preferred_component
    )

    return round(
        final_score,
        2,
    )