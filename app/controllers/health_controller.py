from app.schemas.api import HealthResponse
from datetime import datetime
from fastapi import APIRouter

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)

@router.get("/", response_model=HealthResponse)
async def HealthCheck() -> HealthResponse:
    """Health check endpoint to verify the application's status."""
    return HealthResponse(status="Healthy", timestamp=datetime.utcnow())