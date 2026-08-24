from pathlib import Path
from uuid import uuid4

from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    HTTPException,
    UploadFile,
)
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.candidate import Candidate
from app.models.job import Job
from app.models.resume import Resume
from app.models.screening_result import ScreeningResult
from app.models.skill_match import SkillMatch
from app.schemas.job import JobRequirementExtraction
from app.schemas.screening import (
    CandidateScreeningRequest,
    CandidateScreeningResponse,
    EndToEndScreeningResponse,
)
from app.services.jobs.jd_extractor import (
    JobDescriptionExtractionError,
    extract_job_requirements,
)
from app.services.matching.candidate_screening import (
    screen_candidate,
)
from app.services.matching.screening_adapter import (
    build_screening_request,
)
from app.services.resume.pdf_parser import (
    PDFParsingError,
    extract_text_from_pdf,
)
from app.services.resume.resume_extractor import (
    ResumeExtractionError,
    extract_resume_structure,
)
from app.services.resume.text_cleaner import (
    clean_resume_text,
)


router = APIRouter()

UPLOAD_DIR = Path("uploads")

MAX_FILE_SIZE = 5 * 1024 * 1024


def _save_candidate_screening(
    db: Session,
    job: Job,
    structured_resume,
    cleaned_text: str,
    file_name: str,
    screening_result,
):
    """
    Save candidate, resume, screening result,
    and skill-match evidence for an existing job.
    """

    candidate = Candidate(
        name=structured_resume.name,
        email=structured_resume.email,
        phone=structured_resume.phone,
    )

    db.add(candidate)
    db.flush()

    resume = Resume(
        candidate_id=candidate.id,
        file_name=file_name,
        raw_text=cleaned_text,
        parsed_data=structured_resume.model_dump(),
    )

    db.add(resume)
    db.flush()

    result_row = ScreeningResult(
        candidate_id=candidate.id,
        job_id=job.id,
        required_skill_score=(
            screening_result
            .score_breakdown
            .required_skill_score
        ),
        preferred_skill_score=(
            screening_result
            .score_breakdown
            .preferred_skill_score
        ),
        experience_score=(
            screening_result
            .score_breakdown
            .experience_score
        ),
        education_score=(
            screening_result
            .score_breakdown
            .education_score
        ),
        semantic_score=(
            screening_result
            .score_breakdown
            .semantic_score
        ),
        project_relevance_score=(
            screening_result
            .score_breakdown
            .project_relevance_score
        ),
        final_score=screening_result.final_score,
        confidence_score=(
            screening_result
            .score_breakdown
            .semantic_score
        ),
        recommendation=(
            screening_result.recommendation
        ),
        justification=(
            screening_result.justification
        ),
    )

    db.add(result_row)
    db.flush()

    all_matches = (
        screening_result.required_skill_matches
        + screening_result.preferred_skill_matches
    )

    for match in all_matches:
        similarity_score = (
            match.similarity_score
            if match.similarity_score is not None
            else 0.0
        )

        skill_match = SkillMatch(
            screening_result_id=result_row.id,
            skill_name=match.skill,
            requirement_type=(
                match.requirement_type
            ),
            match_type=match.match_status,
            similarity_score=similarity_score,
            confidence_score=similarity_score,
            evidence=(
                "Matched candidate skill: "
                f"{match.matched_candidate_skill}"
            ),
        )

        db.add(skill_match)

    db.commit()

    db.refresh(candidate)
    db.refresh(resume)
    db.refresh(result_row)

    return (
        candidate,
        resume,
        result_row,
    )


def _build_response(
    job: Job,
    candidate: Candidate,
    resume: Resume,
    result_row: ScreeningResult,
    screening_result,
):
    return {
        "job_id": job.id,
        "candidate_id": candidate.id,
        "resume_id": resume.id,
        "screening_result_id": result_row.id,
        "candidate_name": (
            screening_result.candidate_name
        ),
        "job_role": screening_result.job_role,
        "required_skill_matches": (
            screening_result
            .required_skill_matches
        ),
        "preferred_skill_matches": (
            screening_result
            .preferred_skill_matches
        ),
        "score_breakdown": (
            screening_result.score_breakdown
        ),
        "final_score": (
            screening_result.final_score
        ),
        "recommendation": (
            screening_result.recommendation
        ),
        "justification": (
            screening_result.justification
        ),
    }


@router.post(
    "/screening/evaluate",
    response_model=CandidateScreeningResponse,
)
def evaluate_candidate(
    payload: CandidateScreeningRequest,
):
    result = screen_candidate(payload)

    return {
        "candidate_name": result.candidate_name,
        "job_role": result.job_role,
        "required_skill_matches": (
            result.required_skill_matches
        ),
        "preferred_skill_matches": (
            result.preferred_skill_matches
        ),
        "score_breakdown": (
            result.score_breakdown
        ),
        "final_score": result.final_score,
        "recommendation": result.recommendation,
        "justification": result.justification,
    }


@router.post(
    "/screening/from-resume",
    response_model=EndToEndScreeningResponse,
)
async def screen_resume_with_new_job(
    job_description: str = Form(...),
    file: UploadFile = File(...),
    semantic_threshold: float = Form(0.72),
    db: Session = Depends(get_db),
):
    """
    Create a new job and screen one resume against it.

    This endpoint is useful for quick one-off screening.
    """

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="A resume file name is required.",
        )

    if not file.filename.lower().endswith(
        ".pdf"
    ):
        raise HTTPException(
            status_code=400,
            detail="Only PDF resumes are supported.",
        )

    file_bytes = await file.read()

    if not file_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded resume is empty.",
        )

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail=(
                "Resume PDF must be "
                "5 MB or smaller."
            ),
        )

    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    saved_file_path = (
        UPLOAD_DIR
        / (
            f"{uuid4().hex}_"
            f"{Path(file.filename).name}"
        )
    )

    try:
        saved_file_path.write_bytes(
            file_bytes
        )

        raw_text = extract_text_from_pdf(
            saved_file_path
        )

        cleaned_text = clean_resume_text(
            raw_text
        )

        structured_job = (
            extract_job_requirements(
                job_description
            )
        )

        structured_resume = (
            extract_resume_structure(
                cleaned_text
            )
        )

        screening_request = (
            build_screening_request(
                job=structured_job,
                resume=structured_resume,
                raw_resume_text=cleaned_text,
                semantic_threshold=(
                    semantic_threshold
                ),
            )
        )

        screening_result = (
            screen_candidate(
                screening_request
            )
        )

        job = Job(
            title=(
                structured_job.role
                or "Untitled Job"
            ),
            description=job_description,
            required_skills=(
                structured_job.required_skills
            ),
            preferred_skills=(
                structured_job.preferred_skills
            ),
            minimum_experience=(
                structured_job.minimum_experience
            ),
        )

        db.add(job)
        db.flush()

        (
            candidate,
            resume,
            result_row,
        ) = _save_candidate_screening(
            db=db,
            job=job,
            structured_resume=structured_resume,
            cleaned_text=cleaned_text,
            file_name=file.filename,
            screening_result=screening_result,
        )

        return _build_response(
            job=job,
            candidate=candidate,
            resume=resume,
            result_row=result_row,
            screening_result=screening_result,
        )

    except PDFParsingError as exc:
        db.rollback()

        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc

    except JobDescriptionExtractionError as exc:
        db.rollback()

        raise HTTPException(
            status_code=502,
            detail=str(exc),
        ) from exc

    except ResumeExtractionError as exc:
        db.rollback()

        raise HTTPException(
            status_code=502,
            detail=str(exc),
        ) from exc

    except Exception:
        db.rollback()
        raise

    finally:
        if saved_file_path.exists():
            saved_file_path.unlink()


@router.post(
    "/screening/jobs/{job_id}/from-resume",
    response_model=EndToEndScreeningResponse,
)
async def screen_resume_for_existing_job(
    job_id: int,
    file: UploadFile = File(...),
    semantic_threshold: float = Form(0.72),
    db: Session = Depends(get_db),
):
    """
    Screen a resume against an existing job.

    Multiple candidates can therefore be screened
    against the same job_id and ranked together.
    """

    job = db.get(
        Job,
        job_id,
    )

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found.",
        )

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="A resume file name is required.",
        )

    if not file.filename.lower().endswith(
        ".pdf"
    ):
        raise HTTPException(
            status_code=400,
            detail="Only PDF resumes are supported.",
        )

    file_bytes = await file.read()

    if not file_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded resume is empty.",
        )

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail=(
                "Resume PDF must be "
                "5 MB or smaller."
            ),
        )

    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    saved_file_path = (
        UPLOAD_DIR
        / (
            f"{uuid4().hex}_"
            f"{Path(file.filename).name}"
        )
    )

    try:
        saved_file_path.write_bytes(
            file_bytes
        )

        raw_text = extract_text_from_pdf(
            saved_file_path
        )

        cleaned_text = clean_resume_text(
            raw_text
        )

        structured_resume = (
            extract_resume_structure(
                cleaned_text
            )
        )

        structured_job = (
            JobRequirementExtraction(
                role=job.title,
                required_skills=(
                    job.required_skills
                    or []
                ),
                preferred_skills=(
                    job.preferred_skills
                    or []
                ),
                minimum_experience=(
                    job.minimum_experience
                ),
                education_requirements=[],
                responsibilities=[],
                keywords=[],
            )
        )

        screening_request = (
            build_screening_request(
                job=structured_job,
                resume=structured_resume,
                raw_resume_text=cleaned_text,
                semantic_threshold=(
                    semantic_threshold
                ),
            )
        )

        screening_result = (
            screen_candidate(
                screening_request
            )
        )

        (
            candidate,
            resume,
            result_row,
        ) = _save_candidate_screening(
            db=db,
            job=job,
            structured_resume=structured_resume,
            cleaned_text=cleaned_text,
            file_name=file.filename,
            screening_result=screening_result,
        )

        return _build_response(
            job=job,
            candidate=candidate,
            resume=resume,
            result_row=result_row,
            screening_result=screening_result,
        )

    except PDFParsingError as exc:
        db.rollback()

        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc

    except ResumeExtractionError as exc:
        db.rollback()

        raise HTTPException(
            status_code=502,
            detail=str(exc),
        ) from exc

    except Exception:
        db.rollback()
        raise

    finally:
        if saved_file_path.exists():
            saved_file_path.unlink()