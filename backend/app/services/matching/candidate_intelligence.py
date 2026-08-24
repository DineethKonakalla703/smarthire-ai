from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.candidate import Candidate
from app.models.job import Job
from app.models.screening_result import ScreeningResult
from app.models.skill_match import SkillMatch


def _build_strengths(
    skill_matches: list[SkillMatch],
) -> list[str]:
    strengths: list[str] = []

    for match in skill_matches:
        if match.match_type in {
            "EXACT_MATCH",
            "SEMANTIC_MATCH",
        }:
            strengths.append(
                match.skill_name
            )

    return list(
        dict.fromkeys(strengths)
    )


def _build_skill_gaps(
    skill_matches: list[SkillMatch],
) -> list[str]:
    gaps: list[str] = []

    for match in skill_matches:
        if (
            match.requirement_type == "required"
            and match.match_type == "MISSING"
        ):
            gaps.append(
                match.skill_name
            )

    return list(
        dict.fromkeys(gaps)
    )


def _build_interview_questions(
    strengths: list[str],
    skill_gaps: list[str],
) -> list[dict]:
    questions: list[dict] = []

    for skill in strengths[:3]:
        questions.append(
            {
                "question": (
                    f"Can you describe a real project "
                    f"where you used {skill}?"
                ),
                "category": "strength_validation",
                "related_skill": skill,
            }
        )

    for skill in skill_gaps[:3]:
        questions.append(
            {
                "question": (
                    f"This role requires {skill}. "
                    f"How would you approach a task "
                    f"that depends heavily on it?"
                ),
                "category": "skill_gap",
                "related_skill": skill,
            }
        )

    questions.extend(
        [
            {
                "question": (
                    "Describe a challenging technical "
                    "problem you solved recently."
                ),
                "category": "problem_solving",
                "related_skill": None,
            },
            {
                "question": (
                    "How do you validate the quality "
                    "and reliability of your work?"
                ),
                "category": "quality",
                "related_skill": None,
            },
        ]
    )

    return questions


def get_candidate_intelligence(
    db: Session,
    screening_result_id: int,
) -> dict | None:
    result = db.get(
        ScreeningResult,
        screening_result_id,
    )

    if result is None:
        return None

    candidate = db.get(
        Candidate,
        result.candidate_id,
    )

    job = db.get(
        Job,
        result.job_id,
    )

    statement = (
        select(SkillMatch)
        .where(
            SkillMatch.screening_result_id
            == screening_result_id
        )
        .order_by(
            SkillMatch.id
        )
    )

    skill_matches = list(
        db.execute(
            statement
        ).scalars()
    )

    strengths = _build_strengths(
        skill_matches
    )

    skill_gaps = _build_skill_gaps(
        skill_matches
    )

    interview_questions = (
        _build_interview_questions(
            strengths=strengths,
            skill_gaps=skill_gaps,
        )
    )

    skill_insights = []

    for match in skill_matches:
        skill_insights.append(
            {
                "skill": match.skill_name,
                "requirement_type": (
                    match.requirement_type
                ),
                "match_status": (
                    match.match_type
                ),
                "matched_candidate_skill": None,
                "similarity_score": (
                    match.similarity_score
                ),
                "evidence": (
                    match.evidence
                ),
            }
        )

    return {
        "screening_result_id": (
            result.id
        ),
        "candidate_id": (
            result.candidate_id
        ),
        "candidate_name": (
            candidate.name
            if candidate
            else None
        ),
        "job_id": (
            result.job_id
        ),
        "job_role": (
            job.title
            if job
            else "Unknown Job"
        ),
        "final_score": (
            result.final_score
        ),
        "recommendation": (
            result.recommendation
        ),
        "strengths": strengths,
        "skill_gaps": skill_gaps,
        "skill_insights": skill_insights,
        "interview_questions": (
            interview_questions
        ),
        "justification": (
            result.justification
        ),
    }


def compare_candidates_for_job(
    db: Session,
    job_id: int,
) -> list[dict]:
    statement = (
        select(
            ScreeningResult,
            Candidate,
        )
        .join(
            Candidate,
            ScreeningResult.candidate_id
            == Candidate.id,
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

    comparison: list[dict] = []

    for result, candidate in rows:
        skill_statement = (
            select(SkillMatch)
            .where(
                SkillMatch.screening_result_id
                == result.id
            )
        )

        skill_matches = list(
            db.execute(
                skill_statement
            ).scalars()
        )

        comparison.append(
            {
                "candidate_id": (
                    candidate.id
                ),
                "candidate_name": (
                    candidate.name
                ),
                "final_score": (
                    result.final_score
                ),
                "recommendation": (
                    result.recommendation
                ),
                "strengths": (
                    _build_strengths(
                        skill_matches
                    )
                ),
                "skill_gaps": (
                    _build_skill_gaps(
                        skill_matches
                    )
                ),
            }
        )

    return comparison