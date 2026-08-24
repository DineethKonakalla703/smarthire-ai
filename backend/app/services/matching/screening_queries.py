from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.candidate import Candidate
from app.models.job import Job
from app.models.screening_result import ScreeningResult


def get_screening_history(
    db: Session,
    limit: int = 50,
) -> list[dict]:
    """
    Return the most recent candidate screening results.
    """

    statement = (
        select(
            ScreeningResult,
            Candidate,
            Job,
        )
        .join(
            Candidate,
            ScreeningResult.candidate_id
            == Candidate.id,
        )
        .join(
            Job,
            ScreeningResult.job_id
            == Job.id,
        )
        .order_by(
            ScreeningResult.created_at.desc()
        )
        .limit(limit)
    )

    rows = db.execute(
        statement
    ).all()

    results: list[dict] = []

    for screening_result, candidate, job in rows:
        results.append(
            {
                "screening_result_id": (
                    screening_result.id
                ),
                "candidate_id": candidate.id,
                "candidate_name": candidate.name,
                "job_id": job.id,
                "job_role": job.title,
                "final_score": (
                    screening_result.final_score
                ),
                "recommendation": (
                    screening_result.recommendation
                ),
                "created_at": (
                    screening_result.created_at
                ),
            }
        )

    return results


def get_candidate_rankings(
    db: Session,
    job_id: int,
) -> list[dict]:
    """
    Rank candidates for one job by final score.
    """

    statement = (
        select(
            ScreeningResult,
            Candidate,
            Job,
        )
        .join(
            Candidate,
            ScreeningResult.candidate_id
            == Candidate.id,
        )
        .join(
            Job,
            ScreeningResult.job_id
            == Job.id,
        )
        .where(
            ScreeningResult.job_id
            == job_id
        )
        .order_by(
            ScreeningResult.final_score.desc()
        )
    )

    rows = db.execute(
        statement
    ).all()

    rankings: list[dict] = []

    for rank, row in enumerate(
        rows,
        start=1,
    ):
        (
            screening_result,
            candidate,
            job,
        ) = row

        rankings.append(
            {
                "rank": rank,
                "screening_result_id": (
                    screening_result.id
                ),
                "candidate_id": candidate.id,
                "candidate_name": candidate.name,
                "job_id": job.id,
                "job_role": job.title,
                "final_score": (
                    screening_result.final_score
                ),
                "recommendation": (
                    screening_result.recommendation
                ),
            }
        )

    return rankings