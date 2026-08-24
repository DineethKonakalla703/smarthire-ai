from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.resume import (
    ResumeAnalyzeResponse,
    ResumeUploadResponse,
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


@router.post(
    "/resumes/upload",
    response_model=ResumeUploadResponse,
)
async def upload_resume(
    file: UploadFile = File(...),
):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="A file name is required.",
        )

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF resumes are supported.",
        )

    if file.content_type not in {
        "application/pdf",
        "application/octet-stream",
    }:
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF content type.",
        )

    file_bytes = await file.read()

    if not file_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty.",
        )

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Resume PDF must be 5 MB or smaller.",
        )

    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    unique_file_name = (
        f"{uuid4().hex}_{Path(file.filename).name}"
    )

    saved_file_path = (
        UPLOAD_DIR / unique_file_name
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

        return {
            "file_name": file.filename,
            "content_type": file.content_type,
            "file_size_bytes": len(file_bytes),
            "page_text_extracted": True,
            "character_count": len(cleaned_text),
            "text": cleaned_text,
        }

    except PDFParsingError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc

    finally:
        if saved_file_path.exists():
            saved_file_path.unlink()
            
    
    
@router.post(
    "/resumes/analyze",
    response_model=ResumeAnalyzeResponse,
)
async def analyze_resume(
    file: UploadFile = File(...),
):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="A file name is required.",
        )

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF resumes are supported.",
        )

    if file.content_type not in {
        "application/pdf",
        "application/octet-stream",
    }:
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF content type.",
        )

    file_bytes = await file.read()

    if not file_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty.",
        )

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Resume PDF must be 5 MB or smaller.",
        )

    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    unique_file_name = (
        f"{uuid4().hex}_{Path(file.filename).name}"
    )

    saved_file_path = (
        UPLOAD_DIR / unique_file_name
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

        structured_data = extract_resume_structure(
            cleaned_text
        )

        return {
            "file_name": file.filename,
            "file_size_bytes": len(file_bytes),
            "extracted_text_length": len(cleaned_text),
            "structured_data": structured_data,
        }

    except PDFParsingError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc

    except ResumeExtractionError as exc:
        raise HTTPException(
            status_code=502,
            detail=str(exc),
        ) from exc

    finally:
        if saved_file_path.exists():
            saved_file_path.unlink()        