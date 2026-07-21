"""Filesystem utility helpers."""

from pathlib import Path


def ensure_dir(path: Path | str) -> Path:
    """Create a directory (and parents) if it doesn't exist, and return it."""
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path


def safe_filename(name: str) -> str:
    """Strip characters that are unsafe in filenames across platforms."""
    keep = "-_.() "
    cleaned = "".join(c for c in name if c.isalnum() or c in keep)
    return cleaned.strip().replace(" ", "_") or "unnamed"
