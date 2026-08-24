from pydantic import BaseModel, Field


class SkillInsight(BaseModel):
    skill: str
    requirement_type: str
    match_status: str
    matched_candidate_skill: str | None = None
    similarity_score: float | None = None
    evidence: str | None = None


class InterviewQuestionItem(BaseModel):
    question: str
    category: str
    related_skill: str | None = None


class CandidateIntelligenceResponse(BaseModel):
    screening_result_id: int
    candidate_id: int
    candidate_name: str | None
    job_id: int
    job_role: str

    final_score: float
    recommendation: str

    strengths: list[str] = Field(
        default_factory=list
    )

    skill_gaps: list[str] = Field(
        default_factory=list
    )

    skill_insights: list[SkillInsight] = Field(
        default_factory=list
    )

    interview_questions: list[
        InterviewQuestionItem
    ] = Field(
        default_factory=list
    )

    justification: str


class CandidateComparisonItem(BaseModel):
    candidate_id: int
    candidate_name: str | None
    final_score: float
    recommendation: str

    strengths: list[str] = Field(
        default_factory=list
    )

    skill_gaps: list[str] = Field(
        default_factory=list
    )


class CandidateComparisonResponse(BaseModel):
    job_id: int

    candidates: list[
        CandidateComparisonItem
    ]