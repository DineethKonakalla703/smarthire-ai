from sqlalchemy import Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class SkillMatch(Base):
    __tablename__ = "skill_matches"

    id: Mapped[int] = mapped_column(primary_key=True)

    screening_result_id: Mapped[int] = mapped_column(
        ForeignKey(
            "screening_results.id",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    skill_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    requirement_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    match_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    similarity_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    confidence_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    evidence: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    screening_result = relationship(
        "ScreeningResult",
        back_populates="skill_matches",
    )