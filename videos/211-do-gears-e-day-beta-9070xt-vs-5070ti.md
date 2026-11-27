# 211 · Daniel Owen: Gears of War: E-Day beta, RX 9070 XT vs RTX 5070 Ti at every preset

- **Channel:** Daniel Owen
- **Title:** 9070 XT vs 5070 Ti- Gears of War E-Day Beta Low, Med, High, Ultra, Ludicrous, DLSS vs FSR vs Native
- **URL:** https://www.youtube.com/watch?v=fepvHS2D3_M
- **Date:** 2026-08-07 (30 min)
- **Transcript:** `sources/transcripts/20260807_9070-xt-vs-5070-ti-gears-of-war-e-day-beta-low-med_fepvHS2D3_M/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below. The captions often write the 5070 Ti as "5700 XT" or "570 Ti" and the 9070 XT as "9700 XT", "970 XT" or "7900 XT"; the context makes the card clear. The 9800X3D is captioned once as "7900 X3D".
- **Sponsor:** none spoken.
- Follow-up to video 212 (open beta, day one). Requirements discussed in video 203.

## Test setup

| Item | Detail |
|---|---|
| CPU | Ryzen 7 9800X3D (both GPUs) |
| GPUs | Asus Prime RTX 5070 Ti; ASRock RX 9070 XT Monster Hunter Wilds Edition; both stock, review samples |
| Drivers | Latest at filming |
| Test | Built-in benchmark of the multiplayer open beta (pre-release); no live gameplay |
| Output | 1440p |
| Native AA | TSR on both cards (apples to apples) |
| Upscaling | DLSS vs FSR 4 (shipped in the game), Balanced; not equal image quality |
| Presets | Low, Medium, High, Ultra, Ludicrous, Ludicrous + hair strands on + VRS off |
| Capture | Second PC, HDMI capture card at 60 FPS; judge smoothness by the frame time graph |
| AMD utilization | Read from AMD driver software, since MSI Afterburner misreported it |

Hair strands default to off and variable rate shading (VRS) to on, even on an RTX 5090. Every preset uses hardware ray tracing; the game needs RT hardware to run.

## Preset scaling on the RTX 5070 Ti (1440p, 9800X3D)

| Comparison | Native TSR | DLSS Balanced |
|---|---|---|
| Maximum (Ludicrous + hair + VRS off) vs Low | 27 vs 105 (almost 4x) | 56 vs about 130 (a little over 2x; GPU underused at Low, CPU-limited) |
| Ludicrous + hair + VRS off vs Ludicrous default | 1 FPS apart | not tested |
| Ludicrous vs Ultra | Ultra "basically doubling", nearly 60 | 57 vs 98 (+72%) |
| Ultra vs High | 58 vs 77 (+33%) | +16% (FPS not spoken; GPU usage drops, CPU limit) |
| High vs Medium | 77 vs 85 (+10%) | +7% (FPS not spoken; CPU-limited on both) |
| Medium vs Low | 85 vs 105 (+24%) | 122 vs 130 (+7%; mostly CPU-limited) |

## RX 9070 XT vs RTX 5070 Ti (1440p, 9800X3D)

| Preset | Mode | RX 9070 XT | RTX 5070 Ti | Lead |
|---|---|---|---|---|
| Low | Native TSR | 118 | 105 | 9070 XT +12% (some CPU limit) |
| Low | FSR 4 / DLSS Balanced | 131 | 130 | 101% vs 100%, tied; CPU-limited at times (the captions do not tie each number to a card; 130 matches the 5070 Ti scaling run) |
| Medium | Native TSR | 93 | 85 | 9070 XT +9% |
| Medium | FSR 4 / DLSS Balanced | 126 | 122 | 9070 XT +3%; both CPU-limited |
| High | Native TSR | 83 | 77 | 9070 XT +8% |
| High | FSR 4 / DLSS Balanced | 121 | 114 | 9070 XT +6%; some CPU limit |
| Ultra | Native TSR | 60 | 58 | 9070 XT +3% (2 FPS) |
| Ultra | FSR 4 / DLSS Balanced | 101 | 98 | 9070 XT +3% |
| Ludicrous | Native TSR | 21 | 28 | 5070 Ti +33% |
| Ludicrous | FSR 4 / DLSS Balanced | 48 | 57 | 5070 Ti +19% |
| Ludicrous + hair + VRS off | Native TSR | 21 | 27 | 5070 Ti +29% |
| Ludicrous + hair + VRS off | FSR 4 / DLSS Balanced | 47 | 56 | 5070 Ti +19% |

No VRAM, temperature or power figure is spoken. The FPS values are averages; no 1% low is spoken.

## Creator's conclusions

- **High is the sweet spot preset** for this GPU class: +33% over Ultra, while Medium adds only 10%. Low adds 24% over Medium and still keeps the overall look; consider it only on low-end hardware.
- Ludicrous is for future hardware: Ultra at native looks better than Ludicrous with Balanced upscaling at about the same FPS.
- Every preset that runs at usable FPS favours the RX 9070 XT (3-12%); only Ludicrous, likely a very heavy ray tracing load (his guess), favours the 5070 Ti.
- AMD's lower driver overhead may help when CPU-limited (his suggestion).
- The CPU is the bigger worry: even the 9800X3D struggles to average much over 100-120 FPS, and the Ryzen 5 5600X topped out around 60-70 FPS (video 212). With an older CPU, Ultra at native TSR may be the right choice, since lowering settings or upscaling gains nothing.
- 90-100 FPS is reachable on this class at Ultra with some upscaling if the CPU keeps up.
- Open beta, built-in benchmark: the October release may perform differently.

## Relevance to the build

- Supports the **RX 9070 XT over the RTX 5070 Ti**: the AMD card leads at every usable preset at 1440p, and the 5070 Ti costs about 48% more in Brazil. Only Ludicrous, which neither card runs at playable FPS natively, reverses it.
- At 1440p High native the 9070 XT averages 83 FPS, and 121 FPS with FSR 4 Balanced; at Ultra native, 60 FPS. The RX 9070 GRE and 9060 XT were not tested; expecting proportionally less is inference.
- CPU: at upscaled 1440p even a 9800X3D caps at about 120-130 FPS. A Ryzen 5 7600 will cap lower (inference; not tested), and the Ryzen 5 5600X class tops out near 60-70 FPS (video 212). In this game, pairing a 9070 XT with a Ryzen 5 5600 wastes much of the GPU (inference from videos 211 and 212).
