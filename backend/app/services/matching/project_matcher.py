from app.services.matching.skill_normalizer import (
    normalize_skills,
)


def calculate_project_relevance_score(
    required_skills: list[str],
    preferred_skills: list[str],
    project_technologies: list[str],
) -> float:
    """
    Calculate project relevance based on skill overlap
    between job requirements and candidate projects.
    """

    job_skills = normalize_skills(
        required_skills
        + preferred_skills
    )

    candidate_project_skills = normalize_skills(
        project_technologies
    )

    if not job_skills:
        return 100.0

    if not candidate_project_skills:
        return 0.0

    job_lookup = {
        skill.lower()
        for skill in job_skills
    }

    candidate_lookup = {
        skill.lower()
        for skill in candidate_project_skills
    }

    matched = (
        job_lookup
        & candidate_lookup
    )

    score = (
        len(matched)
        / len(job_lookup)
    ) * 100

    return round(
        score,
        2,
    )