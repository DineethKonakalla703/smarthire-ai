from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.job import Job
from app.schemas.job import (
    JobCreateResponse,
    JobDescriptionInput,
    JobRequirementExtraction,
)
from app.services.jobs.jd_extractor import (
    JobDescriptionExtractionError,
    extract_job_requirements,
)


router = APIRouter()


@router.post(
    "/jobs/analyze",
    response_model=JobRequirementExtraction,
)
def analyze_job_description(
    payload: JobDescriptionInput,
):
    try:
        structured_job = extract_job_requirements(
            payload.description
        )

        return structured_job

    except JobDescriptionExtractionError as exc:
        raise HTTPException(
            status_code=502,
            detail=str(exc),
        ) from exc


@router.post(
    "/jobs",
    response_model=JobCreateResponse,
)
def create_job(
    payload: JobDescriptionInput,
    db: Session = Depends(get_db),
):
    try:
        structured_job = extract_job_requirements(
            payload.description
        )

    except JobDescriptionExtractionError as exc:
        raise HTTPException(
            status_code=502,
            detail=str(exc),
        ) from exc

    title = (
        structured_job.role
        if structured_job.role
        else "Untitled Job"
    )

    job = Job(
        title=title,
        description=payload.description,
        required_skills=structured_job.required_skills,
        preferred_skills=structured_job.preferred_skills,
        minimum_experience=structured_job.minimum_experience,
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return job