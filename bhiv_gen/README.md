BHIV_GEN internal modules

- `generator.py` — deterministic frame renderer. Replaceable with a neural `LatentGenerator` implementation.
- `assembler.py` — assembles frames into MP4, writes subtitles & metadata.
- `interfaces.py` — abstract generator and super-resolution interfaces.
- `rl_evaluator.py` — evidence-only evaluator for temporal consistency and scores.

Design
- Deterministic by default, accepts a `seed` in the scene spec.
