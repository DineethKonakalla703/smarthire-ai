from pydantic import BaseModel, Field


class JobDescriptionInput(BaseModel):
    description: str


class JobRequirementExtraction(BaseModel):
    role: str | None = None

    required_skills: list[str] = Field(
        default_factory=list
    )

    preferred_skills: list[str] = Field(
        default_factory=list
    )

    minimum_experience: float | None = None

    education_requirements: list[str] = Field(
        default_factory=list
    )

    responsibilities: list[str] = Field(
        default_factory=list
    )

    keywords: list[str] = Field(
        default_factory=list
    )


class JobCreateResponse(BaseModel):
    id: int
    title: str
    description: str
    required_skills: list[str]
    preferred_skills: list[str]
    minimum_experience: float | None