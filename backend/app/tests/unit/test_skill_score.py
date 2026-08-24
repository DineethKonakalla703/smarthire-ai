from app.services.matching.skill_score import (
    calculate_skill_score,
)


def test_skill_score():
    result = calculate_skill_score(
        required_coverage=75.0,
        preferred_coverage=50.0,
    )

    assert result == 70.0


def test_full_skill_score():
    result = calculate_skill_score(
        required_coverage=100.0,
        preferred_coverage=100.0,
    )

    assert result == 100.0


def test_zero_skill_score():
    result = calculate_skill_score(
        required_coverage=0.0,
        preferred_coverage=0.0,
    )

    assert result == 0.0