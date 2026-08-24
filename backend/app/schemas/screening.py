from pydantic import BaseModel, Field


class ScreeningJobInput(BaseModel):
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


class ScreeningProjectInput(BaseModel):
    name: str | None = None

    description: str | None = None

    technologies: list[str] = Field(
        default_factory=list
    )


class ScreeningCandidateInput(BaseModel):
    name: str | None = None

    skills: list[str] = Field(
        default_factory=list
    )

    total_experience_years: float | None = None

    education: list[str] = Field(
        default_factory=list
    )

    projects: list[ScreeningProjectInput] = Field(
        default_factory=list
    )


class CandidateScreeningRequest(BaseModel):
    job: ScreeningJobInput

    candidate: ScreeningCandidateInput

    semantic_threshold: float = 0.72


class ScreeningSkillMatch(BaseModel):
    skill: str
    requirement_type: str
    match_status: str

    matched_candidate_skill: str | None = None

    similarity_score: float | None = None


class ScreeningScoreBreakdown(BaseModel):
    required_skill_score: float
    preferred_skill_score: float
    experience_score: float
    education_score: float
    semantic_score: float
    project_relevance_score: float


class CandidateScreeningResponse(BaseModel):
    candidate_name: str | None
    job_role: str | None

    required_skill_matches: list[
        ScreeningSkillMatch
    ]

    preferred_skill_matches: list[
        ScreeningSkillMatch
    ]

    score_breakdown: ScreeningScoreBreakdown

    final_score: float

    recommendation: str

    justification: str


class EndToEndScreeningResponse(
    CandidateScreeningResponse
):
    job_id: int
    candidate_id: int
    resume_id: int
    screening_result_id: int