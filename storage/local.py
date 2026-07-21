"""
Local disk storage backend — the only backend used in Phase 1.

This is plain infrastructure (not an AI model), so it is fully implemented
now. Phase 3 adds a cloud-backed implementation of the same StorageBackend
interface without requiring changes anywhere this one is used.
"""

from pathlib import Path

from core.exceptions import StorageError
from storage.base import StorageBackend


class LocalStorageBackend(StorageBackend):
    """Stores assets as plain files under a root directory on local disk."""

    def __init__(self, root_path: Path) -> None:
        self._root = Path(root_path)
        self._root.mkdir(parents=True, exist_ok=True)

    def _resolve(self, relative_path: str) -> Path:
        path = (self._root / relative_path).resolve()
        root = self._root.resolve()
        if root != path and root not in path.parents:
            raise StorageError(f"Path escapes storage root: {relative_path}")
        return path

    def save(self, relative_path: str, data: bytes) -> Path:
        path = self._resolve(relative_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def load(self, relative_path: str) -> bytes:
        path = self._resolve(relative_path)
        if not path.exists():
            raise StorageError(f"No such file: {relative_path}")
        return path.read_bytes()

    def exists(self, relative_path: str) -> bool:
        return self._resolve(relative_path).exists()

    def delete(self, relative_path: str) -> None:
        path = self._resolve(relative_path)
        if path.exists():
            path.unlink()
