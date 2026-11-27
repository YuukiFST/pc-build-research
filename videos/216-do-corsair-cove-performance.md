# 216 · Daniel Owen: Corsair Cove PC performance

- **Channel:** Daniel Owen
- **Title:** Corsair Cove PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=8oCrU5f8zV4
- **Date:** 2026-07-29 (28 min)
- **Transcript:** `sources/transcripts/20260729_corsair-cove-pc-performance-tested_8oCrU5f8zV4/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; the on-screen overlay (average, 1% low, VRAM) is mostly not read aloud.
- **Sponsor:** none. Review key; Owen is a Gamesplanet affiliate (promo code captioned "Corsair Daniel", 33% off), stated as not a sponsored review.

## Game

| Item | Value |
|---|---|
| Genre | Pirate city builder (Tropico-like), turn-based card and dice battles |
| Engine | Unreal Engine 5 |
| Release | 2026-07-31 |
| Minimum GPU (official) | GTX 1660 Super (only spec spoken) |
| Test save | About 8 hours of base building |

## Test setup

- Systems: RTX 5090 + Ryzen 7 9800X3D; RTX 3060 + Ryzen 5 5600X; RTX 4070 Super + Ryzen 5 5600X with 32 GB DDR4; GTX 1070 (stand-in for the 1660 Super) on the 5600X system (inference: platform not restated for the 1070).
- 1440p display unless stated. Manual gameplay: panning, zooming, sim at up to 3x speed. Frame generation off.
- The game pre-compiles shaders at first start (CPU at 100% on all cores; the load screen says so).
- Footage captured at 60 FPS without VRR, so tearing in the video is a capture artifact.

## Results

| GPU + CPU | Resolution | Settings | Upscaling | FPS (spoken) | Limit |
|---|---|---|---|---|---|
| RTX 5090 + 9800X3D | 4K | Max | Native | About 90; about 100 zoomed out; about 79 zoomed in; "around 80" typical | GPU |
| RTX 5090 + 9800X3D | 4K | Max | DLSS Quality | Over 100 | |
| Steam Deck | | Lowest | Upscaling | Below 30, blurry; "not worth playing" | |
| RTX 3060 + 5600X | 1440p | Auto: mostly Medium, mesh shadow LOD High | DLSS Quality | Below 60, dips to upper 40s | GPU (99% usage, CPU cores near maxed) |
| RTX 3060 + 5600X | 1440p | Auto Medium | DLSS Ultra Performance | not spoken | Still mostly GPU |
| RTX 3060 + 5600X | 1440p | Auto Medium | DLSS Balanced | Close to 60, dips into the 50s | GPU |
| RTX 3060 + 5600X | 1440p | Medium | DLSS Quality | Battle screens run faster than city view (no number) | |
| RTX 4070 Super + 5600X | 1440p | Auto: near max, mesh shadow LOD High | DLSS Balanced | Around 70; "at least 60 to 70" | CPU / platform (GPU 70-80%, CPU up to 80-something %) |
| RTX 4070 Super + 5600X | 1440p | Near max | DLAA (native) | Around 60, holds near 60 zoomed in | GPU (maxed) |
| GTX 1070 + 5600X | 1440p | Auto: Medium-ish | TSR at minimum render scale | 40-something, "extremely blurry" | |
| GTX 1070 + 5600X | 1440p | Medium | TSR 67-68% | Around 30 | |
| GTX 1070 + 5600X | 1080p | Medium | Native (100%) | 30-ish, not locked | |
| GTX 1070 + 5600X | 1080p | Medium | TSR about 80% | Closer to a locked 30 | |
| GTX 1070 + 5600X | 1080p | Minimum (shadows off) | Native | Around 40 | |

- VRAM on the RTX 4070 Super at 1440p near max DLAA: "well below 8 GB".
- The sim at 3x speed did not change FPS much on the 1070; on the 3060 it briefly dropped GPU usage.
- Visuals: shadows rotate with the camera as if the sun were fixed to the screen; pop-in of models and shadows even at max, more at Medium.

## Creator's conclusions

- Heavier than expected for a city builder: under 100 FPS at 4K max on an RTX 5090.
- A city builder does not need high frame rates; 40 FPS is playable here.
- A Ryzen 5 5600X becomes the limit with an RTX 4070 Super at DLSS Balanced, at about 60-70 FPS; raise GPU load (DLAA) instead.
- About an RTX 4070 Super is needed to max the game at native 1440p for about 60 FPS.
- Minimum-class GPUs give about 30 FPS at 1080p Medium.

## Relevance to the build

- The RX 9070 GRE / RTX 5070 class is at or above an RTX 4070 Super (general knowledge), so about 60 FPS at 1440p max native is expected; the RX 9060 XT 16GB is below it and would need upscaling at 1440p max (inference; no AMD card tested).
- VRAM is not a concern: under 8 GB at 1440p near max.
- CPU: a 6-core Zen 3 (Ryzen 5 5600X class) caps this simulation game at about 60-70 FPS. That is enough for the genre, so the AM4 Ryzen 5 5600 budget pick holds here. The Ryzen 5 7600 should cap higher (inference; not tested).
- Base size was about 8 hours in; larger late-game cities may load the CPU more (Owen's caveat).
