"""
Pipeline stage definitions for the Phase 1 MVP flow.

Each class below is an interface for one step of:
    script -> scene breakdown -> images -> video clips -> narration -> assembly

Concrete implementations are added once the corresponding model provider is
wired up in later milestones. Defining them now fixes the shape of the
pipeline so the orchestrator and API can be built against a stable contract.
"""

from enum import Enum

from pipeline.base import PipelineContext, PipelineStage


class StageName(str, Enum):
    SCRIPT_BREAKDOWN = "script_breakdown"
    IMAGE_GENERATION = "image_generation"
    VIDEO_GENERATION = "video_generation"
    NARRATION = "narration"
    ASSEMBLY = "assembly"


class ScriptBreakdownStage(PipelineStage):
    """Splits the raw script into scenes using the registered LLM provider."""

    @property
    def name(self) -> str:
        return StageName.SCRIPT_BREAKDOWN.value

    def execute(self, context: PipelineContext) -> PipelineContext:
        raise NotImplementedError("Implemented when the LLM provider is added.")


class ImageGenerationStage(PipelineStage):
    """Generates a keyframe image for each scene."""

    @property
    def name(self) -> str:
        return StageName.IMAGE_GENERATION.value

    def execute(self, context: PipelineContext) -> PipelineContext:
        raise NotImplementedError("Implemented when the image provider is added.")


class VideoGenerationStage(PipelineStage):
    """Animates each scene's keyframe image into a video clip."""

    @property
    def name(self) -> str:
        return StageName.VIDEO_GENERATION.value

    def execute(self, context: PipelineContext) -> PipelineContext:
        raise NotImplementedError("Implemented when the video provider is added.")


class NarrationStage(PipelineStage):
    """Generates narration audio for each scene using a standard TTS voice."""

    @property
    def name(self) -> str:
        return StageName.NARRATION.value

    def execute(self, context: PipelineContext) -> PipelineContext:
        raise NotImplementedError("Implemented when the TTS provider is added.")


class AssemblyStage(PipelineStage):
    """Combines scene clips and narration into the final exported video."""

    @property
    def name(self) -> str:
        return StageName.ASSEMBLY.value

    def execute(self, context: PipelineContext) -> PipelineContext:
        raise NotImplementedError("Implemented when the FFmpeg assembly step is added.")
