from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class ScreeningResult(Base):
    __tablename__ = "screening_results"

    id: Mapped[int] = mapped_column(primary_key=True)

    candidate_id: Mapped[int] = mapped_column(
        ForeignKey(
            "candidates.id",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    job_id: Mapped[int] = mapped_column(
        ForeignKey(
            "jobs.id",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    required_skill_score: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    preferred_skill_score: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    experience_score: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    education_score: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    semantic_score: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    project_relevance_score: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    final_score: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    confidence_score: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    recommendation: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    justification: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    candidate = relationship(
        "Candidate",
        back_populates="screening_results",
    )

    job = relationship(
        "Job",
        back_populates="screening_results",
    )

    skill_matches = relationship(
        "SkillMatch",
        back_populates="screening_result",
        cascade="all, delete-orphan",
    )

    interview_questions = relationship(
        "InterviewQuestion",
        back_populates="screening_result",
        cascade="all, delete-orphan",
    )