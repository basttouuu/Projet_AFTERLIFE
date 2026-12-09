"""Route de supervision (FT-11)."""

from fastapi import APIRouter, Response, status
from pydantic import BaseModel

from app import db

router = APIRouter(tags=["supervision"])


class HealthStatus(BaseModel):
    status: str
    database: str


@router.get("/health", response_model=HealthStatus)
def health(response: Response) -> HealthStatus:
    if db.database_is_up():
        return HealthStatus(status="ok", database="ok")
    response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return HealthStatus(status="degraded", database="unreachable")
