# AI Video Platform

A self-hosted, open-source-model-based pipeline for generating YouTube
videos (Shorts and long-form) from a script — built to be model-agnostic,
modular, and scalable from a solo-creator MVP up to a production system.

Full architecture rationale and model choices are in `docs/architecture.md`
and `docs/roadmap.md`.

## Current status

**Milestone 4: project scaffolding.** This is the software foundation only
— no AI models are wired up yet. The app runs locally, exposes a health
check endpoint, and every future piece (LLM, image gen, video gen, TTS,
pipeline stages, storage) has a defined interface ready to be implemented
in the next milestones.

## Project structure

```
ai-video-platform/
├── backend/              # FastAPI app
│   ├── main.py            # App entrypoint / factory
│   └── api/
│       ├── deps.py         # Dependency injection (settings, registry, storage)
│       └── routes/         # API route modules
├── config/
│   └── settings.py         # Centralized, typed configuration (env-based)
├── core/
│   ├── logging.py           # Logging setup
│   └── exceptions.py        # Application exception hierarchy
├── models/                # Model abstraction layer — INTERFACES ONLY
│   ├── base.py              # Shared ModelProvider interface
│   ├── llm.py                # Story/scene generation + prompt enhancement
│   ├── image_generation.py   # Text-to-image (+ reference conditioning)
│   ├── video_generation.py   # Text-to-video / image-to-video
│   ├── tts.py                 # Text-to-speech (+ voice cloning later)
│   └── registry.py            # Swappable provider registry
├── pipeline/               # Pipeline interfaces — NO AI CODE YET
│   ├── base.py               # PipelineStage / PipelineContext
│   ├── stages.py              # Script breakdown, image/video/narration/assembly
│   └── orchestrator.py        # Runs stages in order (fully implemented — plain wiring)
├── storage/
│   ├── base.py                # StorageBackend interface
│   └── local.py                # Local disk implementation (Phase 1)
├── utils/
│   ├── ids.py                  # ID generation
│   └── files.py                 # Filesystem helpers
├── docs/
│   ├── architecture.md          # System architecture reference
│   └── roadmap.md                # Phase 1 / 2 / 3 plan
├── tests/
│   └── test_health.py            # Smoke test for the health endpoint
├── requirements.txt
├── pyproject.toml
├── .env.example
└── .gitignore
```

## Setup

Requires Python 3.11+.

```bash
# 1. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install dependencies (lightweight — no AI/ML libraries yet)
pip install -r requirements.txt

# 3. Create your local config
cp .env.example .env

# 4. Run the API
python -m uvicorn backend.main:app --reload
```

Then visit `http://localhost:8000/api/v1/health` — you should see:

```json
{"status": "ok", "app_name": "AI Video Platform", "environment": "development", "debug": true}
```

## Running tests

```bash
pytest
```

## What's intentionally NOT here yet

- No AI models or heavy ML dependencies (torch, diffusers, transformers, etc.)
- No concrete implementations of `LLMProvider`, `ImageGenerationProvider`,
  `VideoGenerationProvider`, or `TextToSpeechProvider` — interfaces only.
- No concrete pipeline stage logic — the stages exist as typed interfaces
  that raise `NotImplementedError`, ready to be filled in.
- No GPU, cloud, or paid infrastructure of any kind.

These are added incrementally in the milestones that follow, per
`docs/roadmap.md`.

## Design principle: model-agnostic by construction

Nothing in `backend/` or `pipeline/` ever imports a concrete AI model or
SDK. It only depends on the interfaces in `models/`. A concrete provider
is a class that implements one of those interfaces and registers itself
with `ModelRegistry` — swapping models later is additive, not a rewrite.
