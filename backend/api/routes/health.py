"""Health check endpoint — verifies the API is up and shows its configuration."""

from fastapi import APIRouter, Depends

from backend.api.deps import get_app_settings
from config.settings import Settings

router = APIRouter()


@router.get("/health")
def health_check(settings: Settings = Depends(get_app_settings)) -> dict:
    """Basic liveness/readiness check.

    Returns app name, environment, and debug status so it's easy to
    confirm which configuration a running instance is using.
    """
    return {
        "status": "ok",
        "app_name": settings.app_name,
        "environment": settings.app_env,
        "debug": settings.debug,
    }
