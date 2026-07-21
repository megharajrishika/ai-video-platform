"""
Pipeline orchestrator.

This is plain wiring logic, not AI code, so it is fully implemented now:
it runs a list of stages in order against a shared context and reports
progress. Later milestones plug in real stages (see pipeline/stages.py);
this file does not need to change when they do.
"""

from collections.abc import Callable, Sequence

from core.exceptions import PipelineError
from core.logging import get_logger
from pipeline.base import PipelineContext, PipelineStage

logger = get_logger(__name__)

ProgressCallback = Callable[[str, int, int], None]


class PipelineOrchestrator:
    """Runs an ordered sequence of PipelineStage objects."""

    def __init__(self, stages: Sequence[PipelineStage]) -> None:
        if not stages:
            raise PipelineError("Pipeline must have at least one stage.")
        self._stages = list(stages)

    def run(
        self,
        context: PipelineContext,
        on_progress: ProgressCallback | None = None,
    ) -> PipelineContext:
        """Execute every stage in order, returning the final context.

        `on_progress`, if given, is called as (stage_name, index, total)
        before each stage runs — useful for a future UI progress bar.
        """
        total = len(self._stages)
        for index, stage in enumerate(self._stages, start=1):
            logger.info("Running stage %s (%d/%d)", stage.name, index, total)
            if on_progress:
                on_progress(stage.name, index, total)
            try:
                context = stage.execute(context)
            except NotImplementedError:
                raise
            except Exception as exc:
                raise PipelineError(
                    f"Stage '{stage.name}' failed: {exc}",
                    details={"stage": stage.name},
                ) from exc
        return context
