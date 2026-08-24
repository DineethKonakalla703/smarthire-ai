from pydantic import BaseModel

from app.schemas.resume_extraction import ResumeExtraction


class ResumeUploadResponse(BaseModel):
    file_name: str
    content_type: str | None
    file_size_bytes: int
    page_text_extracted: bool
    character_count: int
    text: str


class ResumeAnalyzeResponse(BaseModel):
    file_name: str
    file_size_bytes: int
    extracted_text_length: int
    structured_data: ResumeExtraction