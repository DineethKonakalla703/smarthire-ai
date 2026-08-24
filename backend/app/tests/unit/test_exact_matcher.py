from app.services.matching.exact_matcher import (
    exact_match_skills,
)


def test_exact_required_skill_matching():
    result = exact_match_skills(
        required_skills=[
            "Python",
            "AWS",
            "Spark",
            "Kubernetes",
        ],
        preferred_skills=[],
        candidate_skills=[
            "Python",
            "Amazon Web Services",
            "PySpark",
        ],
    )

    assert result.required_matched_count == 3
    assert result.required_total_count == 4
    assert result.required_coverage == 75.0


def test_preferred_skill_matching():
    result = exact_match_skills(
        required_skills=[],
        preferred_skills=[
            "Docker",
            "PostgreSQL",
        ],
        candidate_skills=[
            "Docker",
        ],
    )

    assert result.preferred_matched_count == 1
    assert result.preferred_total_count == 2
    assert result.preferred_coverage == 50.0


def test_alias_matching():
    result = exact_match_skills(
        required_skills=[
            "AWS",
            "Spark",
            "PostgreSQL",
            "Kubernetes",
        ],
        preferred_skills=[],
        candidate_skills=[
            "Amazon Web Services",
            "PySpark",
            "Postgres",
            "K8s",
        ],
    )

    assert result.required_matched_count == 4
    assert result.required_coverage == 100.0


def test_missing_skill():
    result = exact_match_skills(
        required_skills=[
            "Python",
            "Java",
        ],
        preferred_skills=[],
        candidate_skills=[
            "Python",
        ],
    )

    assert (
        result.required_matches[0].match_status
        == "EXACT_MATCH"
    )

    assert (
        result.required_matches[1].match_status
        == "MISSING"
    )


def test_empty_skill_requirements():
    result = exact_match_skills(
        required_skills=[],
        preferred_skills=[],
        candidate_skills=[
            "Python",
        ],
    )

    assert result.required_coverage == 100.0
    assert result.preferred_coverage == 100.0