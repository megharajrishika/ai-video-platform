# Roadmap

## Phase 1 — MVP: core generation engine

Goal: type a script in, get a complete, YouTube-ready video out (standard
AI voice narration — no cloning yet).

- Model abstraction layer (structural, built first)
- LLM: scene breakdown + prompt enhancement (Qwen)
- Image generation: Qwen-Image (Apache 2.0 — commercial-safe)
- Video generation: Wan2.2 (text-to-video + image-to-video)
- Narration: standard TTS voice (Chatterbox, no cloning)
- Scene assembly: FFmpeg
- Storage: local disk
- Backend: FastAPI + simple in-process pipeline runner (no queue yet)
- Interface: minimal — enough to submit a script and download the result

## Phase 2 — Quality & realism

- Character consistency (reference-conditioned image generation)
- Voice cloning (Chatterbox zero-shot)
- Lip sync (MuseTalk)
- Background music (Stable Audio Open)
- Sound effects (Stable Audio Open)
- Subtitle generation (Whisper)
- Video upscaling (Real-ESRGAN)
- Frame interpolation (RIFE)

## Phase 3 — Production & scaling

- Job queue (Celery + Redis) replacing the simple sequential runner
- Proper database (PostgreSQL) replacing local/flat-file tracking
- Cloud storage (MinIO or S3) replacing local disk
- User accounts / auth
- Full frontend dashboard (Next.js)
- Monitoring, retries, cost tracking, GPU worker autoscaling

## Licensing notes carried into implementation

- Avoid MusicGen for commercial use (CC BY-NC — non-commercial only).
- FLUX.2 [dev] self-hosted weights are non-commercial only; Qwen-Image
  (Apache 2.0) is the MVP-safe default. Revisit FLUX.2 once a paid
  self-host commercial license (or a licensed API provider) makes sense.
- Re-check Stable Audio Open's revenue-threshold terms once the channel
  is monetized.
