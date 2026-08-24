from dataclasses import dataclass

from app.services.matching.exact_matcher import (
    exact_match_skills,
)
from app.services.matching.semantic_matcher import (
    DEFAULT_SEMANTIC_THRESHOLD,
    semantic_match_skill,
)


@dataclass
class HybridSkillMatch:
    skill: str
    requirement_type: str
    match_status: str
    matched_candidate_skill: str | None
    similarity_score: float | None


def hybrid_match_required_skills(
    required_skills: list[str],
    candidate_skills: list[str],
    semantic_threshold: float = DEFAULT_SEMANTIC_THRESHOLD,
) -> list[HybridSkillMatch]:
    """
    Match required job skills against candidate skills.

    Matching priority:

    1. EXACT_MATCH
    2. SEMANTIC_MATCH
    3. MISSING
    """

    exact_summary = exact_match_skills(
        required_skills=required_skills,
        preferred_skills=[],
        candidate_skills=candidate_skills,
    )

    results: list[HybridSkillMatch] = []

    for exact_result in exact_summary.required_matches:

        if exact_result.match_status == "EXACT_MATCH":
            results.append(
                HybridSkillMatch(
                    skill=exact_result.skill,
                    requirement_type="required",
                    match_status="EXACT_MATCH",
                    matched_candidate_skill=exact_result.skill,
                    similarity_score=1.0,
                )
            )

            continue

        semantic_result = semantic_match_skill(
            required_skill=exact_result.skill,
            candidate_skills=candidate_skills,
            threshold=semantic_threshold,
        )

        results.append(
            HybridSkillMatch(
                skill=exact_result.skill,
                requirement_type="required",
                match_status=semantic_result.match_status,
                matched_candidate_skill=(
                    semantic_result.best_candidate_skill
                ),
                similarity_score=(
                    semantic_result.similarity_score
                ),
            )
        )

    return results