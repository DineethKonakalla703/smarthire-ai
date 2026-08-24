from pydantic import BaseModel, Field


class HybridSkillMatchRequest(BaseModel):
    required_skills: list[str] = Field(
        default_factory=list
    )

    candidate_skills: list[str] = Field(
        default_factory=list
    )

    semantic_threshold: float = 0.72


class HybridSkillMatchItem(BaseModel):
    skill: str
    requirement_type: str
    match_status: str
    matched_candidate_skill: str | None
    similarity_score: float | None


class HybridSkillMatchResponse(BaseModel):
    matches: list[HybridSkillMatchItem]
    semantic_threshold: float