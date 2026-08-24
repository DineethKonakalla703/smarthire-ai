from dataclasses import dataclass

from app.services.matching.skill_normalizer import (
    normalize_skills,
)


@dataclass
class SkillMatchResult:
    skill: str
    requirement_type: str
    match_status: str


@dataclass
class ExactMatchSummary:
    required_matches: list[SkillMatchResult]
    preferred_matches: list[SkillMatchResult]

    required_matched_count: int
    required_total_count: int

    preferred_matched_count: int
    preferred_total_count: int

    required_coverage: float
    preferred_coverage: float


def _calculate_coverage(
    matched_count: int,
    total_count: int,
) -> float:
    if total_count == 0:
        return 100.0

    return round(
        (matched_count / total_count) * 100,
        2,
    )


def _match_skill_group(
    required_skills: list[str],
    candidate_skills: set[str],
    requirement_type: str,
) -> list[SkillMatchResult]:
    results: list[SkillMatchResult] = []

    for skill in required_skills:
        skill_key = skill.lower()

        if skill_key in candidate_skills:
            match_status = "EXACT_MATCH"
        else:
            match_status = "MISSING"

        results.append(
            SkillMatchResult(
                skill=skill,
                requirement_type=requirement_type,
                match_status=match_status,
            )
        )

    return results


def exact_match_skills(
    required_skills: list[str],
    preferred_skills: list[str],
    candidate_skills: list[str],
) -> ExactMatchSummary:
    """
    Compare normalized job skills against candidate skills.
    """

    normalized_required = normalize_skills(
        required_skills
    )

    normalized_preferred = normalize_skills(
        preferred_skills
    )

    normalized_candidate = normalize_skills(
        candidate_skills
    )

    candidate_lookup = {
        skill.lower()
        for skill in normalized_candidate
    }

    required_matches = _match_skill_group(
        normalized_required,
        candidate_lookup,
        "required",
    )

    preferred_matches = _match_skill_group(
        normalized_preferred,
        candidate_lookup,
        "preferred",
    )

    required_matched_count = sum(
        1
        for match in required_matches
        if match.match_status == "EXACT_MATCH"
    )

    preferred_matched_count = sum(
        1
        for match in preferred_matches
        if match.match_status == "EXACT_MATCH"
    )

    required_total_count = len(
        required_matches
    )

    preferred_total_count = len(
        preferred_matches
    )

    return ExactMatchSummary(
        required_matches=required_matches,
        preferred_matches=preferred_matches,
        required_matched_count=required_matched_count,
        required_total_count=required_total_count,
        preferred_matched_count=preferred_matched_count,
        preferred_total_count=preferred_total_count,
        required_coverage=_calculate_coverage(
            required_matched_count,
            required_total_count,
        ),
        preferred_coverage=_calculate_coverage(
            preferred_matched_count,
            preferred_total_count,
        ),
    )