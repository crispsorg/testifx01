"""Health check endpoints for Kubernetes probes."""
from fastapi import APIRouter, Response

router = APIRouter(tags=["health"])


@router.get("/healthz")
async def liveness():
    """Liveness probe - is the process alive?"""
    return {"status": "healthy"}


@router.get("/ready")
async def readiness():
    """Readiness probe - is the service ready to accept traffic?"""
    # TODO: Add dependency checks (database, cache, etc.)
    # Example:
    # try:
    #     await database.execute("SELECT 1")
    # except Exception:
    #     return Response(status_code=503, content='{"status": "not ready"}')

    return {"status": "ready"}