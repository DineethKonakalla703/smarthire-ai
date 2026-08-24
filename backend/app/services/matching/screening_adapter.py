from app.schemas.job import JobRequirementExtraction
from app.schemas.resume_extraction import ResumeExtraction
from app.schemas.screening import CandidateScreeningRequest
from app.services.resume.experience_extractor import (
    extract_total_experience_years,
)


def build_screening_request(
    job: JobRequirementExtraction,
    resume: ResumeExtraction,
    raw_resume_text: str,
    semantic_threshold: float = 0.72,
) -> CandidateScreeningRequest:
    """
    Convert extracted JD and resume structures
    into the candidate screening format.
    """

    education: list[str] = []

    for item in resume.education:
        parts = [
            item.degree,
            item.field_of_study,
            item.institution,
        ]

        education_text = " ".join(
            part
            for part in parts
            if part
        ).strip()

        if education_text:
            education.append(
                education_text
            )

    projects: list[dict] = []

    for project in resume.projects:
        projects.append(
            {
                "name": project.name,
                "description": project.description,
                "technologies": project.technologies,
            }
        )

    total_experience = extract_total_experience_years(
        raw_resume_text
    )

    return CandidateScreeningRequest(
        job={
            "role": job.role,
            "required_skills": job.required_skills,
            "preferred_skills": job.preferred_skills,
            "minimum_experience": job.minimum_experience,
            "education_requirements": (
                job.education_requirements
            ),
        },
        candidate={
            "name": resume.name,
            "skills": resume.skills,
            "total_experience_years": total_experience,
            "education": education,
            "projects": projects,
        },
        semantic_threshold=semantic_threshold,
    )