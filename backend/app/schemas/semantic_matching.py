from pydantic import BaseModel, Field


class SemanticSkillMatchRequest(BaseModel):
    required_skills: list[str] = Field(
        default_factory=list
    )

    candidate_skills: list[str] = Field(
        default_factory=list
    )

    threshold: float = 0.72


class SemanticSkillMatchItem(BaseModel):
    required_skill: str
    best_candidate_skill: str | None
    similarity_score: float
    match_status: str


class SemanticSkillMatchResponse(BaseModel):
    matches: list[SemanticSkillMatchItem]
    threshold: float