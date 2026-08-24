from datetime import datetime

from pydantic import BaseModel


class ScreeningHistoryItem(BaseModel):
    screening_result_id: int
    candidate_id: int
    candidate_name: str | None

    job_id: int
    job_role: str

    final_score: float
    recommendation: str

    created_at: datetime


class ScreeningHistoryResponse(BaseModel):
    results: list[ScreeningHistoryItem]


class CandidateRankingItem(BaseModel):
    rank: int

    screening_result_id: int

    candidate_id: int
    candidate_name: str | None

    job_id: int
    job_role: str

    final_score: float
    recommendation: str


class CandidateRankingResponse(BaseModel):
    job_id: int
    candidates: list[CandidateRankingItem]