from dataclasses import dataclass

from app.schemas.screening import (
    CandidateScreeningRequest,
)
from app.services.matching.education_matcher import (
    calculate_education_score,
)
from app.services.matching.experience_matcher import (
    calculate_experience_score,
)
from app.services.matching.hybrid_matcher import (
    HybridSkillMatch,
    hybrid_match_required_skills,
)
from app.services.matching.project_matcher import (
    calculate_project_relevance_score,
)


@dataclass
class ScreeningScoreBreakdownData:
    required_skill_score: float
    preferred_skill_score: float
    experience_score: float
    education_score: float
    semantic_score: float
    project_relevance_score: float


@dataclass
class CandidateScreeningResult:
    candidate_name: str | None
    job_role: str | None

    required_skill_matches: list[HybridSkillMatch]
    preferred_skill_matches: list[HybridSkillMatch]

    score_breakdown: ScreeningScoreBreakdownData

    final_score: float
    recommendation: str
    justification: str


def _calculate_match_coverage(
    matches: list[HybridSkillMatch],
) -> float:
    if not matches:
        return 100.0

    matched_count = sum(
        1
        for match in matches
        if match.match_status
        in {
            "EXACT_MATCH",
            "SEMANTIC_MATCH",
        }
    )

    return round(
        (
            matched_count
            / len(matches)
        )
        * 100,
        2,
    )


def _calculate_semantic_score(
    matches: list[HybridSkillMatch],
) -> float:
    """
    Calculate average semantic/evidence confidence.

    Exact matches contribute 1.0.
    Semantic and missing matches use their actual
    similarity score.
    """

    if not matches:
        return 100.0

    scores: list[float] = []

    for match in matches:

        if match.match_status == "EXACT_MATCH":
            scores.append(
                1.0
            )

        elif match.similarity_score is not None:
            scores.append(
                max(
                    0.0,
                    min(
                        match.similarity_score,
                        1.0,
                    ),
                )
            )

        else:
            scores.append(
                0.0
            )

    average = (
        sum(scores)
        / len(scores)
    )

    return round(
        average * 100,
        2,
    )


def _get_recommendation(
    final_score: float,
) -> str:
    if final_score >= 75:
        return "SHORTLIST"

    if final_score >= 55:
        return "REVIEW"

    return "REJECT"


def _build_justification(
    required_matches: list[HybridSkillMatch],
    preferred_matches: list[HybridSkillMatch],
    experience_score: float,
    final_score: float,
    recommendation: str,
) -> str:

    matched_required = [
        match.skill
        for match in required_matches
        if match.match_status
        in {
            "EXACT_MATCH",
            "SEMANTIC_MATCH",
        }
    ]

    missing_required = [
        match.skill
        for match in required_matches
        if match.match_status == "MISSING"
    ]

    matched_preferred = [
        match.skill
        for match in preferred_matches
        if match.match_status
        in {
            "EXACT_MATCH",
            "SEMANTIC_MATCH",
        }
    ]

    parts: list[str] = []

    if matched_required:
        parts.append(
            "Matched required skills: "
            + ", ".join(
                matched_required
            )
            + "."
        )

    if missing_required:
        parts.append(
            "Missing required skills: "
            + ", ".join(
                missing_required
            )
            + "."
        )

    if matched_preferred:
        parts.append(
            "Matched preferred skills: "
            + ", ".join(
                matched_preferred
            )
            + "."
        )

    parts.append(
        f"Experience compatibility score: "
        f"{experience_score:.2f}%."
    )

    parts.append(
        f"Overall score: "
        f"{final_score:.2f}%."
    )

    parts.append(
        f"Recommendation: {recommendation}."
    )

    return " ".join(
        parts
    )


def screen_candidate(
    request: CandidateScreeningRequest,
) -> CandidateScreeningResult:

    job = request.job
    candidate = request.candidate

    # ---------------------------------------------
    # Required skill matching
    # ---------------------------------------------

    required_matches = (
        hybrid_match_required_skills(
            required_skills=job.required_skills,
            candidate_skills=candidate.skills,
            semantic_threshold=(
                request.semantic_threshold
            ),
        )
    )

    # ---------------------------------------------
    # Preferred skill matching
    # ---------------------------------------------

    preferred_matches = (
        hybrid_match_required_skills(
            required_skills=job.preferred_skills,
            candidate_skills=candidate.skills,
            semantic_threshold=(
                request.semantic_threshold
            ),
        )
    )

    for match in preferred_matches:
        match.requirement_type = "preferred"

    # ---------------------------------------------
    # Skill coverage
    # ---------------------------------------------

    required_skill_score = (
        _calculate_match_coverage(
            required_matches
        )
    )

    preferred_skill_score = (
        _calculate_match_coverage(
            preferred_matches
        )
    )

    # ---------------------------------------------
    # Experience
    # ---------------------------------------------

    experience_score = (
        calculate_experience_score(
            candidate_experience=(
                candidate.total_experience_years
            ),
            minimum_experience=(
                job.minimum_experience
            ),
        )
    )

    # ---------------------------------------------
    # Education
    # ---------------------------------------------

    education_score = (
        calculate_education_score(
            education_requirements=(
                job.education_requirements
            ),
            candidate_education=(
                candidate.education
            ),
        )
    )

    # ---------------------------------------------
    # Semantic score
    # ---------------------------------------------

    semantic_score = (
        _calculate_semantic_score(
            required_matches
        )
    )

    # ---------------------------------------------
    # Project relevance
    # ---------------------------------------------

    project_technologies: list[str] = []

    for project in candidate.projects:
        project_technologies.extend(
            project.technologies
        )

    project_relevance_score = (
        calculate_project_relevance_score(
            required_skills=(
                job.required_skills
            ),
            preferred_skills=(
                job.preferred_skills
            ),
            project_technologies=(
                project_technologies
            ),
        )
    )

    # ---------------------------------------------
    # Weighted final score
    # ---------------------------------------------

    final_score = (
        required_skill_score * 0.35
        + preferred_skill_score * 0.10
        + experience_score * 0.25
        + education_score * 0.10
        + semantic_score * 0.15
        + project_relevance_score * 0.05
    )

    final_score = round(
        final_score,
        2,
    )

    recommendation = (
        _get_recommendation(
            final_score
        )
    )

    justification = (
        _build_justification(
            required_matches=required_matches,
            preferred_matches=preferred_matches,
            experience_score=experience_score,
            final_score=final_score,
            recommendation=recommendation,
        )
    )

    score_breakdown = (
        ScreeningScoreBreakdownData(
            required_skill_score=(
                required_skill_score
            ),
            preferred_skill_score=(
                preferred_skill_score
            ),
            experience_score=(
                experience_score
            ),
            education_score=(
                education_score
            ),
            semantic_score=(
                semantic_score
            ),
            project_relevance_score=(
                project_relevance_score
            ),
        )
    )

    return CandidateScreeningResult(
        candidate_name=candidate.name,
        job_role=job.role,
        required_skill_matches=(
            required_matches
        ),
        preferred_skill_matches=(
            preferred_matches
        ),
        score_breakdown=score_breakdown,
        final_score=final_score,
        recommendation=recommendation,
        justification=justification,
    )