from pydantic import BaseModel, Field
from datetime import datetime

class HealthResponse(BaseModel):
    status: str = Field(..., description="The status of the application")
    timestamp: datetime = Field(..., description="Timestamp of the health check")