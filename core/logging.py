"""
Centralized logging configuration.

`configure_logging()` runs once at application startup (see
backend/main.py). Everywhere else, obtain a logger with
`get_logger(__name__)` rather than configuring logging ad hoc.
"""

import logging
import sys

from config.settings import get_settings

_CONFIGURED = False


def configure_logging() -> None:
    """Configure the root logger for the whole application.

    Safe to call multiple times — configuration only happens once per
    process.
    """
    global _CONFIGURED
    if _CONFIGURED:
        return

    settings = get_settings()

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    handler = logging.StreamHandler(stream=sys.stdout)
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.setLevel(settings.log_level)
    root_logger.handlers.clear()
    root_logger.addHandler(handler)

    # Quiet down noisy third-party loggers by default.
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)

    _CONFIGURED = True


def get_logger(name: str) -> logging.Logger:
    """Return a module-level logger, configuring logging on first use."""
    configure_logging()
    return logging.getLogger(name)
