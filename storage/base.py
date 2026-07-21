"""Storage backend interface."""

from abc import ABC, abstractmethod
from pathlib import Path


class StorageBackend(ABC):
    """Interface for persisting and retrieving generated assets.

    A local-disk implementation is used in Phase 1. Phase 3 adds a
    cloud-backed implementation (e.g. S3/MinIO) behind this same interface.
    """

    @abstractmethod
    def save(self, relative_path: str, data: bytes) -> Path:
        """Write bytes to storage and return the resulting path."""
        raise NotImplementedError

    @abstractmethod
    def load(self, relative_path: str) -> bytes:
        """Read bytes back from storage."""
        raise NotImplementedError

    @abstractmethod
    def exists(self, relative_path: str) -> bool:
        raise NotImplementedError

    @abstractmethod
    def delete(self, relative_path: str) -> None:
        raise NotImplementedError
