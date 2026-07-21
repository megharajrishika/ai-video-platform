"""
LLM provider interface — story/scene generation and prompt enhancement.

A concrete implementation (added in a later milestone) wraps a specific
model, such as Qwen3-32B, behind these methods.
"""

from abc import abstractmethod
from dataclasses import dataclass

from models.base import ModelProvider


@dataclass(frozen=True)
class Scene:
    """A single scene extracted from a script."""

    index: int
    description: str
    narration: str
    visual_prompt: str


@dataclass(frozen=True)
class ScriptBreakdown:
    """The full result of breaking a script into scenes."""

    title: str
    scenes: list[Scene]


class LLMProvider(ModelProvider):
    """Interface for language-model-backed text generation."""

    @abstractmethod
    def break_down_script(self, script: str) -> ScriptBreakdown:
        """Split a raw script/idea into an ordered list of scenes.

        Each scene should carry enough detail (narration line + visual
        description) to drive image and video generation independently.
        """
        raise NotImplementedError

    @abstractmethod
    def enhance_prompt(self, raw_prompt: str) -> str:
        """Expand a short prompt into a detailed, cinematic generation prompt."""
        raise NotImplementedError
