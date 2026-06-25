# BHIV Canonical Cinematic Scene Grammar (Draft)

Purpose: deterministic intermediate representation (IR) for cinematic generation.

Top-level fields
- `scene_id` (string)
- `seed` (int) — deterministic seed for generation
- `width`, `height`, `fps`, `duration`
- `environment`: {`time_of_day`, `weather`, `gravity`, `ambience`}
- `camera`: {
  - `type`: "perspective"|"orthographic",
  - `position`: [x,y,z],
  - `look_at`: [x,y,z],
  - `fov`: float,
  - `lens`: {`aperture`, `focal_length`}
}
- `actors`: list of actor nodes

Actor node
- `id`, `name`, `prototype` (reference), `transform` (position/rotation/scale),
- `appearance`: material descriptor or style token,
- `motion`: spline or keyframes (time, transform),
- `props`: child objects

Scene sequencing
- `shots`: ordered list of shots where each shot references camera and timeline ranges
- `transitions`: {type, duration}

Determinism rules
- All procedural choices must be seedable. No external nondeterministic RNG.
- Any neural components must accept and expose seeds and deterministic sampling configs.

Outputs
- Frame sequence (PNG/EXR), assembled MP4, subtitle file (SRT/TTML), metadata JSON, evidence JSON
