from fastapi import APIRouter

from app.api.routes.candidate_intelligence import (
    router as candidate_intelligence_router,
)
from app.api.routes.health import (
    router as health_router,
)
from app.api.routes.jobs import (
    router as jobs_router,
)
from app.api.routes.matching import (
    router as matching_router,
)
from app.api.routes.resumes import (
    router as resumes_router,
)
from app.api.routes.screening import (
    router as screening_router,
)
from app.api.routes.screening_history import (
    router as screening_history_router,
)


api_router = APIRouter()


api_router.include_router(
    health_router,
    tags=["Health"],
)


api_router.include_router(
    resumes_router,
    tags=["Resumes"],
)


api_router.include_router(
    jobs_router,
    tags=["Jobs"],
)


api_router.include_router(
    matching_router,
    tags=["Matching"],
)


api_router.include_router(
    screening_router,
    tags=["Screening"],
)


api_router.include_router(
    screening_history_router,
    tags=["Screening"],
)


api_router.include_router(
    candidate_intelligence_router,
    tags=["Candidate Intelligence"],
)