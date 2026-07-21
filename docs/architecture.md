# Architecture overview

This document summarizes the system architecture agreed on in Milestone 2,
as a reference for anyone (including future-you) reading the codebase.

## Layers

1. **Client / UI** — where scripts are written and generated videos are
   reviewed. Minimal in Phase 1; a full dashboard is added in Phase 3.
2. **Backend API** (`backend/`) — FastAPI app handling requests and project
   state.
3. **Job orchestrator** (`pipeline/orchestrator.py`) — runs the pipeline
   stages in order. A simple in-process runner in Phase 1; replaced by a
   Celery + Redis queue in Phase 3 without changing the stage interfaces.
4. **Model abstraction layer** (`models/`) — every AI capability (LLM,
   image generation, video generation, TTS, ...) is defined as an abstract
   interface here. Concrete providers are registered against
   `models/registry.py` at startup, so swapping a model is a
   configuration/registration change, never a rewrite of calling code.
5. **Storage layer** (`storage/`) — local disk in Phase 1, S3/MinIO-backed
   in Phase 3, behind the same `StorageBackend` interface.

## Pipeline flow (Phase 1 MVP)

```
script
  -> ScriptBreakdownStage   (LLM splits script into scenes)
  -> ImageGenerationStage   (keyframe image per scene)
  -> VideoGenerationStage   (image-to-video per scene)
  -> NarrationStage         (standard-voice TTS per scene)
  -> AssemblyStage          (FFmpeg combines everything into one video)
```

Each stage is defined in `pipeline/stages.py` as an interface only; the
concrete implementation is added in the milestone that wires up the
corresponding model provider.

## Why the abstraction layer matters

Application code (pipeline stages, API routes) depends only on the
interfaces in `models/`. It asks `ModelRegistry.get("llm")` (or `"image"`,
`"video"`, `"tts"`) and receives whatever concrete provider is currently
registered. Replacing, say, the video model in six months means writing a
new class that implements `VideoGenerationProvider` and registering it —
nothing in `pipeline/` or `backend/` changes.

See `docs/roadmap.md` for how this maps onto the three build phases.
