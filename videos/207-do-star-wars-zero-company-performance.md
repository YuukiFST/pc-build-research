# 207 · Daniel Owen: Star Wars Zero Company PC performance

- **Channel:** Daniel Owen
- **Title:** Star Wars Zero Company PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=rpYPS7eymns
- **Date:** 2026-08-28 (11 min)
- **Transcript:** `sources/transcripts/20260828_star-wars-zero-company-pc-performance-tested_rpYPS7eymns/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; the official requirements are on screen but not read aloud.
- **Sponsor:** none spoken.
- A short, informal test on one mini PC, not Owen's usual multi-GPU bench. Turn-based tactics (XCOM style) with third-person exploration and cutscenes.

## Test setup

| Part | Spec |
|---|---|
| GPU | RTX 4060 (desktop GPU in a small mini PC; temperatures "fairly high", values not spoken) |
| CPU | Ryzen 9 7940HX, 16 cores / 32 threads |
| RAM | 32 GB DDR5-5200 (laptop memory) |

- Official recommended GPU: RTX 3080 for 1440p high (spoken); minimum not read aloud.

## Results (RTX 4060)

| Resolution, preset, upscaling | Avg FPS | 1% low | Notes |
|---|---|---|---|
| 1440p native, medium | ~30 (often below 30) | in the teens | constant stutter on the frame-time graph |
| 1440p medium, DLSS Balanced | near 60, dips below | around 40; 30s in places; 30 in a cutscene | stutter on scene transitions, slow texture loading |
| Same, environment geometry detail on (standing still) | ~60 | not spoken | |
| Same, environment geometry detail off (standing still) | ~80, upper 70s | not spoken | |
| Same, detail off, panning the camera | under 60 at times | ~28 | frame-time spikes remain |

- VRAM: 6 GB per-process at 1440p native medium; Owen rules out VRAM as the cause.
- "Environment geometry detail" toggles virtualized high-fidelity geometry; the in-game text says newer cards are unlikely to gain from turning it off.

## Steam reviews cited (performance complaints)

| CPU | GPU | RAM |
|---|---|---|
| Ryzen 7 9700X | RX 9060 XT 8GB (captioned "960XT") | 32 GB (reported as 31 GB) |
| Ryzen 9 9950X3D | RTX 5090 | 32 GB |
| Ryzen 7 7800X3D | RTX 4070 Ti Super | 64 GB (reported as 63 GB) |
| Ryzen 7 9800X3D | RTX 5080 | not spoken |

- Reviews are mostly positive; nearly all negative ones are about performance.

## Creator's conclusions

- The stutter, not only the low average, is the problem; even turn-based play feels bad. He plans to refund it.
- Graphics look fine for the genre; the gameplay seems solid.
- He cannot recommend it for smooth gameplay until performance is fixed.

## Relevance to the build

- No build-tier GPU (9060 XT 16GB, 9070 GRE, 9070 XT) was tested. Complaints from 5080/5090 owners point to an engine problem that a faster GPU does not fix (Owen's reading of the reviews, not measured).
- A 4060-class GPU needs DLSS Balanced at 1440p medium for ~60 FPS. A 9060 XT 16GB is roughly a tier above the 4060 (general knowledge), so 1080p or 1440p with upscaling is the likely target; unmeasured.
- Treat it as a launch-state result (August 2026); patches may change it.
