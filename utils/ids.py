"""ID generation utilities."""

import uuid
from datetime import datetime, timezone


def new_id(prefix: str = "") -> str:
    """Generate a short, sortable, unique ID.

    Example: new_id("proj") -> "proj_20260721143210_a1b2c3d4"
    """
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    suffix = uuid.uuid4().hex[:8]
    return f"{prefix}_{timestamp}_{suffix}" if prefix else f"{timestamp}_{suffix}"
