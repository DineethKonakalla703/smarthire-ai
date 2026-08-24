from app.schemas.screening import (
    CandidateScreeningRequest,
)
from app.services.matching.candidate_screening import (
    screen_candidate,
)


def test_strong_candidate_scores_high():
    request = CandidateScreeningRequest(
        job={
            "role": "Data Engineer",
            "required_skills": [
                "Python",
                "AWS",
                "Spark",
            ],
            "preferred_skills": [
                "Docker",
            ],
            "minimum_experience": 3,
            "education_requirements": [],
        },
        candidate={
            "name": "Strong Candidate",
            "skills": [
                "Python",
                "Amazon Web Services",
                "PySpark",
                "Docker",
            ],
            "total_experience_years": 4,
            "education": [],
            "projects": [
                {
                    "name": "ETL Project",
                    "technologies": [
                        "Python",
                        "AWS",
                        "Spark",
                    ],
                }
            ],
        },
    )

    result = screen_candidate(
        request
    )

    assert result.final_score >= 75

    assert (
        result.recommendation
        == "SHORTLIST"
    )


def test_weak_candidate_scores_low():
    request = CandidateScreeningRequest(
        job={
            "role": "Data Engineer",
            "required_skills": [
                "Python",
                "AWS",
                "Spark",
            ],
            "preferred_skills": [
                "Docker",
            ],
            "minimum_experience": 4,
            "education_requirements": [],
        },
        candidate={
            "name": "Weak Candidate",
            "skills": [
                "HTML",
                "CSS",
            ],
            "total_experience_years": 1,
            "education": [],
            "projects": [],
        },
    )

    result = screen_candidate(
        request
    )

    assert result.final_score < 55

    assert (
        result.recommendation
        == "REJECT"
    )