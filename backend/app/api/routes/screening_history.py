from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
)
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.job import Job
from app.schemas.screening_history import (
    CandidateRankingResponse,
    ScreeningHistoryResponse,
)
from app.services.matching.screening_queries import (
    get_candidate_rankings,
    get_screening_history,
)


router = APIRouter()


@router.get(
    "/screening/history",
    response_model=ScreeningHistoryResponse,
)
def screening_history(
    limit: int = Query(
        default=50,
        ge=1,
        le=200,
    ),
    db: Session = Depends(get_db),
):
    results = get_screening_history(
        db=db,
        limit=limit,
    )

    return {
        "results": results
    }


@router.get(
    "/screening/jobs/{job_id}/rankings",
    response_model=CandidateRankingResponse,
)
def candidate_rankings(
    job_id: int,
    db: Session = Depends(get_db),
):
    job = db.get(
        Job,
        job_id,
    )

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found.",
        )

    candidates = get_candidate_rankings(
        db=db,
        job_id=job_id,
    )

    return {
        "job_id": job_id,
        "candidates": candidates,
    }