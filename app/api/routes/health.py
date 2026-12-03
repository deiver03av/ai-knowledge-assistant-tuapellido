from fastapi import APIRouter

<<<<<<< HEAD
router = APIRouter(tags=["health"])


@router.get("/health")
async def health() -> dict[str, str]:
    """Indica que la aplicación está viva."""
    return {"status": "ok"}
=======
from app.schemas.health import HealthResponse


router = APIRouter(tags=["health"])


@router.get(
    "/health",
    response_model=HealthResponse,
)
async def health() -> HealthResponse:
    return HealthResponse(
        service="ai-knowledge-assistant",
        version="0.1.0",
    )
>>>>>>> profe/main
