"""
FastAPI application entrypoint.

Run locally with:
    python -m uvicorn backend.main:app --reload
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from backend.api.routes import health
from config.settings import get_settings
from core.exceptions import AppError
from core.logging import configure_logging, get_logger

configure_logging()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    logger.info("Starting %s (env=%s)", settings.app_name, settings.app_env)
    settings.local_storage_path.mkdir(parents=True, exist_ok=True)
    yield
    logger.info("Shutting down %s", settings.app_name)


def create_app() -> FastAPI:
    """Application factory.

    A factory (rather than a bare module-level app built at import time)
    makes it easy to instantiate the app multiple times in tests, each
    with its own settings if needed.
    """
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        debug=settings.debug,
        lifespan=lifespan,
    )

    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
        logger.error("Unhandled AppError on %s: %s", request.url.path, exc.message)
        return JSONResponse(
            status_code=500,
            content={
                "error": exc.__class__.__name__,
                "message": exc.message,
                "details": exc.details,
            },
        )

    app.include_router(health.router, prefix=settings.api_prefix, tags=["health"])

    return app


app = create_app()
