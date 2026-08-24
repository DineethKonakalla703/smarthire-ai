from app.services.matching.candidate_intelligence import (
    _build_interview_questions,
)


def test_interview_questions_include_strength():
    questions = _build_interview_questions(
        strengths=[
            "Python",
        ],
        skill_gaps=[],
    )

    assert any(
        question["related_skill"] == "Python"
        for question in questions
    )


def test_interview_questions_include_gap():
    questions = _build_interview_questions(
        strengths=[],
        skill_gaps=[
            "Kubernetes",
        ],
    )

    assert any(
        question["related_skill"]
        == "Kubernetes"
        for question in questions
    )


def test_general_questions_exist():
    questions = _build_interview_questions(
        strengths=[],
        skill_gaps=[],
    )

    assert len(questions) >= 2