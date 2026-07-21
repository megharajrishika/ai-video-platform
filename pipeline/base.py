"""
Base interfaces for the video generation pipeline.

A pipeline is an ordered list of `PipelineStage` objects that transform a
shared `PipelineContext` step by step: script -> scenes -> images -> video
clips -> narration -> assembled video. Concrete stages (added in later
milestones) implement `execute()` using the model providers from
models/registry.py; this module defines the shape only.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class PipelineContext:
    """Shared state passed between pipeline stages.

    Each stage reads what it needs from `data` and writes its output back
    into `data`, so later stages (and the orchestrator) can inspect the
    full history of a run.
    """

    project_id: str
    script: str
    output_dir: Path
    data: dict[str, Any] = field(default_factory=dict)


class PipelineStage(ABC):
    """A single step in the video generation pipeline."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Short, human-readable name used for logging and progress reporting."""
        raise NotImplementedError

    @abstractmethod
    def execute(self, context: PipelineContext) -> PipelineContext:
        """Run this stage and return the (possibly updated) context."""
        raise NotImplementedError
