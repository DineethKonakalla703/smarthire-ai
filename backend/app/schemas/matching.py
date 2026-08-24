from pydantic import BaseModel, Field


class SkillNormalizationRequest(BaseModel):
    skills: list[str] = Field(
        default_factory=list
    )


class SkillNormalizationResponse(BaseModel):
    original_skills: list[str]
    normalized_skills: list[str]