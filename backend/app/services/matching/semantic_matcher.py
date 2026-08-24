from dataclasses import dataclass

import numpy as np

from app.services.matching.embedding_service import (
    create_embeddings,
)
from app.services.matching.skill_normalizer import (
    normalize_skills,
)


DEFAULT_SEMANTIC_THRESHOLD = 0.72


@dataclass
class SemanticSkillResult:
    required_skill: str
    best_candidate_skill: str | None
    similarity_score: float
    match_status: str


def _cosine_similarity(
    vector_a,
    vector_b,
) -> float:
    """
    Calculate cosine similarity between two vectors.

    Embeddings are already normalized, but this function
    keeps the calculation explicit.
    """

    denominator = (
        np.linalg.norm(vector_a)
        * np.linalg.norm(vector_b)
    )

    if denominator == 0:
        return 0.0

    similarity = np.dot(
        vector_a,
        vector_b,
    ) / denominator

    return float(similarity)


def semantic_match_skill(
    required_skill: str,
    candidate_skills: list[str],
    threshold: float = DEFAULT_SEMANTIC_THRESHOLD,
) -> SemanticSkillResult:
    """
    Find the candidate skill that is semantically closest
    to one required job skill.
    """

    normalized_required = normalize_skills(
        [required_skill]
    )

    normalized_candidates = normalize_skills(
        candidate_skills
    )

    if not normalized_required:
        return SemanticSkillResult(
            required_skill=required_skill,
            best_candidate_skill=None,
            similarity_score=0.0,
            match_status="MISSING",
        )

    canonical_required = normalized_required[0]

    if not normalized_candidates:
        return SemanticSkillResult(
            required_skill=canonical_required,
            best_candidate_skill=None,
            similarity_score=0.0,
            match_status="MISSING",
        )

    texts = [
        canonical_required,
        *normalized_candidates,
    ]

    embeddings = create_embeddings(
        texts
    )

    required_embedding = embeddings[0]

    candidate_embeddings = embeddings[1:]

    best_skill: str | None = None
    best_score = -1.0

    for skill, embedding in zip(
        normalized_candidates,
        candidate_embeddings,
    ):
        similarity = _cosine_similarity(
            required_embedding,
            embedding,
        )

        if similarity > best_score:
            best_score = similarity
            best_skill = skill

    best_score = round(
        max(best_score, 0.0),
        4,
    )

    if best_score >= threshold:
        match_status = "SEMANTIC_MATCH"
    else:
        match_status = "MISSING"

    return SemanticSkillResult(
        required_skill=canonical_required,
        best_candidate_skill=best_skill,
        similarity_score=best_score,
        match_status=match_status,
    )


def semantic_match_skills(
    required_skills: list[str],
    candidate_skills: list[str],
    threshold: float = DEFAULT_SEMANTIC_THRESHOLD,
) -> list[SemanticSkillResult]:
    """
    Perform semantic matching for a list of required skills.
    """

    results: list[SemanticSkillResult] = []

    for required_skill in required_skills:
        result = semantic_match_skill(
            required_skill=required_skill,
            candidate_skills=candidate_skills,
            threshold=threshold,
        )

        results.append(
            result
        )

    return results