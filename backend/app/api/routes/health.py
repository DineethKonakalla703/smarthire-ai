from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.session import get_db


router = APIRouter()


@router.get("/health")
def health_check(
    db: Session = Depends(get_db),
):
    database_status = "healthy"

    try:
        db.execute(text("SELECT 1"))
    except Exception:
        database_status = "unhealthy"

    return {
        "status": "healthy",
        "service": "SmartHire AI",
        "database": database_status,
    }