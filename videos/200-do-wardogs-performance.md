# 200 · Daniel Owen: WARDOGS PC performance (early access)

- **Channel:** Daniel Owen
- **Title:** WARDOGS PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=2RlCLI0wvNc
- **Date:** 2026-09-12 (18 min)
- **Transcript:** `sources/transcripts/20260912_wardogs-pc-performance-tested_2RlCLI0wvNc/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; most FPS are read loosely off the on-screen overlay during multiplayer matches, not a repeatable benchmark run.
- **Sponsor:** none spoken.
- Early access build of a multiplayer shooter (Arma "King of the Hill" style), over 300,000 concurrent players at the time. Day-one servers were unstable.

## Test setup

| System | CPU | GPU |
|---|---|---|
| Older mid-range | Ryzen 5 5600X | RTX 3060 |
| Modern mid-range | Ryzen 7 9800X3D | RTX 5070 |
| High end | Ryzen 7 9800X3D (inference: same bench, not restated) | RTX 5090 |

- Presets named: potato, medium, high, overkill (maximum). The game defaulted to potato at 1080p DLSS Quality on the RTX 3060 and to high at 1440p DLSS Quality on the RTX 5070.
- The game compiles shaders, yet traversal stutter and random frame-time spikes remain on every system.

## Results

| GPU / CPU | Resolution, preset, upscaling | FPS spoken | 1% low | Limit |
|---|---|---|---|---|
| RTX 3060 / 5600X | 1080p potato, DLSS Quality | dips into the 70s in the helicopter | drops in crowded areas | CPU (GPU usage well below 100%) |
| RTX 3060 / 5600X | 1080p medium, DLSS Quality | 70s flying; mostly over 60 in a base, with dips | not spoken | CPU in populated areas |
| RTX 3060 / 5600X | 1440p medium, DLSS Balanced | ~60, down to ~50; 70s away from crowds | not spoken | balanced GPU/CPU |
| RTX 5070 / 9800X3D | 1440p high, DLSS Quality (default) | mostly over 100, "well over 100" average | not spoken | GPU; bases fine with this CPU |
| RTX 5070 / 9800X3D | 1440p high, native DLAA | 70s-80s flying, well over 100 on the ground; ~100 average | 70 | GPU |
| RTX 5070 / 9800X3D | 1440p overkill, native DLAA | ~80 average, 70s flying, dips below 60 in crowds | around 60, a little below | GPU |
| RTX 5070 / 9800X3D | 1440p overkill, DLSS Balanced | ~120 average | 79 | GPU |
| RTX 5090 | 4K overkill, native | 90-something flying | not spoken | not stated |
| RTX 5090 | 4K overkill, DLSS Performance | ~130 average, higher on foot | not spoken | varies, CPU side |

- VRAM use: not spoken.

## Creator's conclusions

- The CPU is the main limit in crowded areas (bases, many players); the Ryzen 5 5600X struggled there, the 9800X3D kept up.
- GPU scaling is wide thanks to the potato preset; the RTX 5070 runs 1440p native high at ~100 FPS.
- Graphics are "serviceable", with heavy pop-in even at overkill; it is early access, so performance may change.

## Relevance to the build

- A 5070-class GPU (9070 GRE tier, inference from relative performance in other notes) runs this game at 1440p high native around 100 FPS and overkill with upscaling around 120 FPS, if the CPU keeps up.
- The CPU limit shows on a Ryzen 5 5600X in crowded areas, which supports the Ryzen 5 7600 over the AM4 budget path for multiplayer shooters. No AM5 non-X3D CPU was tested, so the 7600's headroom here is untested.
- No AMD GPU and no 1080p result on a modern GPU were tested.
