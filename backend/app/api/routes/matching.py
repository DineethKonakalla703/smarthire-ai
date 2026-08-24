from fastapi import APIRouter

from app.schemas.hybrid_matching import (
    HybridSkillMatchRequest,
    HybridSkillMatchResponse,
)
from app.schemas.matching import (
    SkillNormalizationRequest,
    SkillNormalizationResponse,
)
from app.schemas.semantic_matching import (
    SemanticSkillMatchRequest,
    SemanticSkillMatchResponse,
)
from app.schemas.skill_matching import (
    ExactSkillMatchRequest,
    ExactSkillMatchResponse,
)
from app.services.matching.exact_matcher import (
    exact_match_skills,
)
from app.services.matching.hybrid_matcher import (
    hybrid_match_required_skills,
)
from app.services.matching.semantic_matcher import (
    semantic_match_skills,
)
from app.services.matching.skill_normalizer import (
    normalize_skills,
)
from app.services.matching.skill_score import (
    calculate_skill_score,
)


router = APIRouter()


@router.post(
    "/matching/normalize-skills",
    response_model=SkillNormalizationResponse,
)
def normalize_skill_list(
    payload: SkillNormalizationRequest,
):
    normalized_skills = normalize_skills(
        payload.skills
    )

    return {
        "original_skills": payload.skills,
        "normalized_skills": normalized_skills,
    }


@router.post(
    "/matching/exact-skills",
    response_model=ExactSkillMatchResponse,
)
def match_exact_skills(
    payload: ExactSkillMatchRequest,
):
    result = exact_match_skills(
        required_skills=payload.required_skills,
        preferred_skills=payload.preferred_skills,
        candidate_skills=payload.candidate_skills,
    )

    skill_score = calculate_skill_score(
        required_coverage=result.required_coverage,
        preferred_coverage=result.preferred_coverage,
    )

    return {
        "required_matches": result.required_matches,
        "preferred_matches": result.preferred_matches,
        "required_matched_count": result.required_matched_count,
        "required_total_count": result.required_total_count,
        "preferred_matched_count": result.preferred_matched_count,
        "preferred_total_count": result.preferred_total_count,
        "required_coverage": result.required_coverage,
        "preferred_coverage": result.preferred_coverage,
        "skill_score": skill_score,
    }


@router.post(
    "/matching/semantic-skills",
    response_model=SemanticSkillMatchResponse,
)
def match_semantic_skills(
    payload: SemanticSkillMatchRequest,
):
    results = semantic_match_skills(
        required_skills=payload.required_skills,
        candidate_skills=payload.candidate_skills,
        threshold=payload.threshold,
    )

    return {
        "matches": results,
        "threshold": payload.threshold,
    }


@router.post(
    "/matching/hybrid-skills",
    response_model=HybridSkillMatchResponse,
)
def match_hybrid_skills(
    payload: HybridSkillMatchRequest,
):
    results = hybrid_match_required_skills(
        required_skills=payload.required_skills,
        candidate_skills=payload.candidate_skills,
        semantic_threshold=payload.semantic_threshold,
    )

    return {
        "matches": results,
        "semantic_threshold": payload.semantic_threshold,
    }