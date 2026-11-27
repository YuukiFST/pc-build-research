# 230 · Daniel Owen: 007 First Light PC performance

- **Channel:** Daniel Owen
- **Title:** 007 First Light PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=u_NAOHgYHYs
- **Date:** 2026-05-26 (26 min), pre-launch review build ("a couple of days before it launches")
- **Transcript:** `sources/transcripts/20260526_007-first-light-pc-performance-tested_u_NAOHgYHYs/`
- **Captions:** auto-generated (`en-orig`). The RX 9060 XT is captioned "960 XT"; the RTX 5070 Ti once as "570 Ti". Owen plays live, so FPS are spoken as ranges, not benchmark averages. No VRAM figure is spoken.
- **Sponsor:** none spoken. Owen notes the game is Nvidia-sponsored (GeForce Now bundles).

## Test setup

- High-end platform: Ryzen 7 9800X3D. Low-end platform: Ryzen 5 5600X with RTX 3060 12 GB.
- GPUs: RX 9060 XT 16 GB, RTX 5060 Ti 16 GB, RTX 3060 12 GB, RTX 5070 Ti, RTX 5090.
- Gameplay in a typical mission area, not side-by-side capture.
- Graphics menu: no presets (defaults to High on every PC tried); settings are texture quality, texture filter, level of detail, terrain, shadows, volumetric fog, volumetric effects, global illumination, reflections, plus post-processing. Level of detail and volumetric effects change only from the main menu. Path tracing promised in a later update.
- Upscaling: DLSS 4.5 with native multi-frame generation up to 6X in the menu; an unnamed FSR option that is **not FSR 4** (driver upgrade inactive, older-FSR shimmer). OptiScaler is the workaround.
- Official system requirements: not covered in this video.

## Results (FPS, observed ranges)

| GPU (CPU) | Resolution | Settings | Upscaling | FPS | Notes |
|---|---|---|---|---|---|
| RX 9060 XT 16 GB (9800X3D) | 1440p | Ultra | Native | mid 40s to a little over 60, around 50 typical | Cutscenes dip well below |
| RX 9060 XT 16 GB | 1440p | Ultra | FSR Performance (old FSR) | over 100 (spoken later) | Heavy shimmer on foliage, ropes |
| RX 9060 XT 16 GB | 1440p | All Low | Native | around 70 (from low 50s) | Low settings far from doubling FPS; shadows pop in on fast pans |
| RTX 5060 Ti 16 GB (9800X3D) | 1440p | Ultra | Native | dips to upper 40s, otherwise low 50s | "A few FPS" behind the 9060 XT, broadly similar |
| RTX 5060 Ti 16 GB | 1440p | Ultra | DLSS Quality | not over 60; dips in upper 50s | Small upscaling gain |
| RTX 5060 Ti 16 GB | 1440p | Ultra | DLSS Performance | into the 70s | |
| RTX 5060 Ti 16 GB | 1440p | Ultra | old FSR Performance | over 100 | Worse image |
| RTX 5060 Ti 16 GB | 1440p | Ultra | DLSS + frame gen up to 6X | almost 300 | Motion smoothing, not performance |
| RTX 3060 12 GB (5600X) | 1080p | Ultra | Native | about 40 | |
| RTX 3060 12 GB | 1080p | Ultra | DLSS Quality | upper 40s | |
| RTX 3060 12 GB | 1080p | Ultra | DLSS Balanced | low to mid 50s | |
| RTX 3060 12 GB | 1080p | Ultra | DLSS Performance (540p) | just under 60 | GPU 99%; one CPU thread near 70%, not CPU-bound |
| RTX 3060 12 GB | 1080p | Low, textures Ultra | Native | well under 60 | |
| RTX 3060 12 GB | 1080p | Low, textures Ultra | DLSS Quality (720p) | under 60 | |
| RTX 3060 12 GB | 1080p | Low, textures Ultra | DLSS Performance | mid 60s | |
| RTX 3060 12 GB | 1080p | Low, textures Ultra | old FSR Performance | up to about 80 | **CPU limit of the 5600X: mid 70s to low 80s** (GPU usage drops below 99%) |
| RTX 3060 12 GB | 1440p | Low, textures Ultra | Native | in the 30s | |
| RTX 3060 12 GB | 1440p | Low, textures Ultra | DLSS Performance | mid 40s | |
| RTX 3060 12 GB | 1440p | Low, textures Ultra | old FSR Quality | close to 60 | |
| RTX 5070 Ti (9800X3D) | 1440p | Ultra | Native | 80-90 | DLAA costs 1-2 FPS; Owen would add 2x frame gen |
| RTX 5070 Ti | 4K | Ultra | Native | mid-to-upper 40s, about 50 | |
| RTX 5070 Ti | 4K | Ultra | DLSS Quality | about 70 | Owen's 4K choice |
| RTX 5070 Ti | 4K | Ultra | DLSS Performance | mid 80s | Some foliage flicker |
| RTX 5090 (9800X3D) | 1440p | Ultra | Native | 130-something | |
| RTX 5090 | 4K | Ultra | Native | mid 80s into the 90s | |

## Creator's conclusions

- Ultra at native is less demanding than maxed-out UE5 games, but the game scales down poorly: Low is far from double Ultra, and DLSS upscaling gives a small boost.
- The older FSR gives more FPS than DLSS 4.5 at a large image-quality cost; on old systems it is the way to 60 FPS at 1440p.
- No FSR 4 at launch, in an Nvidia-sponsored title; DLSS 4.5 and native 6X multi-frame generation are well integrated.
- Enjoyable on the 5-year-old RTX 3060 / 5600X PC at 1080p.

## Relevance to the build

- 9060 XT / 5060 Ti 16 GB tier at 1440p Ultra native: about 50 FPS (mid 40s to 60+); 1080p not tested on this tier (inference: 1440p DLSS Balanced/Performance, 70s FPS here, approximates it).
- 9070 GRE / 5070 tier: not tested. 9070 XT / 5070 Ti tier: 80-90 FPS at 1440p Ultra native, so 1440p high refresh needs frame generation.
- AMD caveat: no FSR 4, so the Radeon picks rely on OptiScaler or native resolution in this game.
- CPU: the Ryzen 5 5600X capped the game near 75-80 FPS at low settings, which bears on the AM4 budget build (Ryzen 5 5600 is the same class; inference). The Ryzen 5 7600 was not tested.
- VRAM: no shortfall reported; the 3060 12 GB kept Ultra textures.
