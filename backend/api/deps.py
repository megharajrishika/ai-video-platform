"""
Shared FastAPI dependencies.

Routes should depend on these functions (via `Depends(...)`) rather than
importing settings, the model registry, or storage directly. This keeps
routes testable — tests can override any dependency with a fake or mock.
"""

from functools import lru_cache

from config.settings import Settings, get_settings
from models.registry import ModelRegistry
from storage.base import StorageBackend
from storage.local import LocalStorageBackend


def get_app_settings() -> Settings:
    """Dependency wrapper around `get_settings()`."""
    return get_settings()


@lru_cache
def get_model_registry() -> ModelRegistry:
    """Return the process-wide model registry.

    Later milestones register concrete providers (LLM, image, video, TTS)
    against this registry at startup. Nothing here needs to change when
    that happens.
    """
    return ModelRegistry()


@lru_cache
def get_storage_backend() -> StorageBackend:
    """Return the configured storage backend.

    Local disk today; adding an S3/MinIO backend in Phase 3 means adding a
    new StorageBackend implementation and extending this one function.
    """
    settings = get_settings()
    if settings.storage_backend == "local":
        return LocalStorageBackend(root_path=settings.local_storage_path)
    raise NotImplementedError(f"Unknown storage backend: {settings.storage_backend}")
