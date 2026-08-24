from app.services.matching.hybrid_matcher import (
    hybrid_match_required_skills,
)


def test_exact_match_has_priority():
    result = hybrid_match_required_skills(
        required_skills=[
            "Python",
        ],
        candidate_skills=[
            "Python",
        ],
    )

    assert len(result) == 1

    assert (
        result[0].match_status
        == "EXACT_MATCH"
    )

    assert (
        result[0].similarity_score
        == 1.0
    )


def test_normalized_alias_becomes_exact_match():
    result = hybrid_match_required_skills(
        required_skills=[
            "Natural Language Processing",
        ],
        candidate_skills=[
            "NLP",
        ],
    )

    assert len(result) == 1

    assert (
        result[0].match_status
        == "EXACT_MATCH"
    )


def test_unrelated_skill_remains_missing():
    result = hybrid_match_required_skills(
        required_skills=[
            "Kubernetes",
        ],
        candidate_skills=[
            "HTML",
        ],
        semantic_threshold=0.90,
    )

    assert len(result) == 1

    assert (
        result[0].match_status
        == "MISSING"
    )