from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
)
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.job import Job
from app.schemas.candidate_intelligence import (
    CandidateComparisonResponse,
    CandidateIntelligenceResponse,
)
from app.services.matching.candidate_intelligence import (
    compare_candidates_for_job,
    get_candidate_intelligence,
)


router = APIRouter()


@router.get(
    "/screening/results/{screening_result_id}/intelligence",
    response_model=CandidateIntelligenceResponse,
)
def candidate_intelligence(
    screening_result_id: int,
    db: Session = Depends(get_db),
):
    result = get_candidate_intelligence(
        db=db,
        screening_result_id=screening_result_id,
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Screening result not found.",
        )

    return result


@router.get(
    "/screening/jobs/{job_id}/compare",
    response_model=CandidateComparisonResponse,
)
def compare_candidates(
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

    candidates = (
        compare_candidates_for_job(
            db=db,
            job_id=job_id,
        )
    )

    return {
        "job_id": job_id,
        "candidates": candidates,
    }