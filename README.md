BHIV_GEN — Sovereign Cinematic Generation Sprint

This sprint implements a deterministic, production-oriented cinematic runtime prototype for BHIV_GEN.

Quick start

1. Create a Python environment and install dependencies:

```bash
python -m venv .venv
.
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the demo to generate deterministic frames, an MP4, subtitles, metadata, and evaluation:

```bash
python run_demo.py
```

Outputs are written to `outputs/`.

Notes
- This replaces mocked generation with a deterministic frame-based generator (placeholder for neural models).
- All interfaces are provided so model-backed generators can be plugged in later without changing TANTRA contracts.
