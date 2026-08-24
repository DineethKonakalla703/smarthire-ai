from app.services.matching.experience_matcher import (
    calculate_experience_score,
)


def test_exact_experience_requirement():
    assert (
        calculate_experience_score(
            candidate_experience=3,
            minimum_experience=3,
        )
        == 100.0
    )


def test_experience_above_requirement():
    assert (
        calculate_experience_score(
            candidate_experience=5,
            minimum_experience=3,
        )
        == 100.0
    )


def test_experience_below_requirement():
    assert (
        calculate_experience_score(
            candidate_experience=2,
            minimum_experience=4,
        )
        == 50.0
    )


def test_missing_candidate_experience():
    assert (
        calculate_experience_score(
            candidate_experience=None,
            minimum_experience=3,
        )
        == 0.0
    )


def test_no_job_experience_requirement():
    assert (
        calculate_experience_score(
            candidate_experience=None,
            minimum_experience=None,
        )
        == 100.0
    )