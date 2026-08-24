from pydantic import BaseModel, Field


class ExactSkillMatchRequest(BaseModel):
    required_skills: list[str] = Field(
        default_factory=list
    )

    preferred_skills: list[str] = Field(
        default_factory=list
    )

    candidate_skills: list[str] = Field(
        default_factory=list
    )


class SkillMatchItem(BaseModel):
    skill: str
    requirement_type: str
    match_status: str


class ExactSkillMatchResponse(BaseModel):
    required_matches: list[SkillMatchItem]
    preferred_matches: list[SkillMatchItem]

    required_matched_count: int
    required_total_count: int

    preferred_matched_count: int
    preferred_total_count: int

    required_coverage: float
    preferred_coverage: float

    skill_score: float