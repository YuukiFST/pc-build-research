# 221 · Daniel Owen: RX 9070 XT vs RTX 5070 Ti in Assassin's Creed Black Flag Resynced

- **Channel:** Daniel Owen
- **Title:** 9070 XT vs 5070 Ti in Assassin's Creed Black Flag Resynced
- **URL:** https://www.youtube.com/watch?v=cM1fQi-Q4gQ
- **Date:** 2026-07-09 (20 min)
- **Transcript:** `sources/transcripts/20260709_9070-xt-vs-5070-ti-in-assassin-s-creed-black-flag_cM1fQi-Q4gQ/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; 1% lows are on screen but not spoken. The 9070 XT is captioned "9700 XT" / "970 XT" and the 5070 Ti "5700 Ti" / "570 Ti" at times. The CPU is captioned "9800 XT 3D" (Ryzen 7 9800X3D).
- **Sponsor:** none; Gamesplanet affiliate link (code Daniel, 14% off standard or deluxe).
- Requirements of the same game: video 239 (April 2026).

## Test setup

- **Game:** Ubisoft Anvil engine (not Unreal Engine 5). Built-in benchmark, which includes a ship battle that does not play out identically each run.
- **Cards:** ASRock RX 9070 XT Monster Hunter Wilds Edition and Asus Prime RTX 5070 Ti, review samples at stock.
- **CPU:** Ryzen 7 9800X3D platform, so results are GPU-bound.
- **Native AA:** TAA on both for an apples-to-apples load (not DLAA / FSR native AA).
- **Upscaling:** FSR 4 vs DLSS, Balanced at 1440p, Performance at 4K.
- **Presets:** Ultra High (max), then Very High, then High (two notches below max). Presets change RT quality (likely rays per pixel) but not which RT effects are on.
- **RT modes:** RT Extended (RT global illumination + RT specular reflections), RT Standard (RT GI only), RT off (software GI fallback).

## RT and preset scaling (RTX 5070 Ti only, 4K, Ultra High)

| Output | RT Extended | RT Standard | RT off |
|---|---|---|---|
| 4K native | 41 | 45 (+10%) | 49 (+20%) |
| 4K DLSS Performance | 85 | 89 (+5%) | +13% over Extended (FPS not spoken) |

| Output, RT Standard, DLSS Performance | Ultra High | High |
|---|---|---|
| 4K | 90 | 105 (+17%) |

- The RT cost shrinks with aggressive upscaling (fewer rays at the lower internal resolution); the creator suggests keeping RT maxed when upscaling.

## Results: RX 9070 XT vs RTX 5070 Ti (average FPS)

| Output | Preset, RT | Upscaling | 9070 XT | 5070 Ti | Lead |
|---|---|---|---|---|---|
| 1440p | Ultra High, RT Extended | native TAA | 64 | 62 | 9070 XT +3% |
| 1440p | Ultra High, RT Extended | Balanced | 99 | 90 | 9070 XT +10% |
| 1440p | Ultra High, RT Standard | native TAA | 72 | 68 | 9070 XT +6% |
| 1440p | Ultra High, RT Standard | Balanced | 104 | 94 | 9070 XT +11% |
| 1440p | Ultra High, RT off | native TAA | 81 | 73 | 9070 XT +11% |
| 1440p | Ultra High, RT off | Balanced | 111 | 106 | 9070 XT +5% |
| 1440p | High, RT Standard | native TAA | 89 | 81 | 9070 XT +10% |
| 1440p | High, RT Standard | Balanced | 126 | 116 | 9070 XT +9% |
| 4K | Ultra High, RT Extended | native TAA | 40 | 41 | 5070 Ti +3% |
| 4K | Ultra High, RT Extended | Performance | 92 | 85 | 9070 XT +8% |
| 4K | Ultra High, RT Standard | native TAA | 47 | 45 | 9070 XT +4% |
| 4K | Ultra High, RT Standard | Performance | 97 | 90 | 9070 XT +8% |
| 4K | Ultra High, RT off | native TAA | 54 | 49 | 9070 XT +10% |
| 4K | Ultra High, RT off | Performance | 104 | 97 | 9070 XT +7% |
| 4K | High, RT Standard | native TAA | 57 | 54 | 9070 XT +6% |
| 4K | High, RT Standard | Performance | 117 | 105 | 9070 XT +11% |

- No 1080p test and no VRAM figure spoken.

## Creator's conclusions

- The 9070 XT is faster in this game even with RT maxed; the 5070 Ti's only lead is 4K native max (1 FPS).
- DLSS is slightly sharper than FSR 4 on fine detail (tree leaves, castle stonework); both "extremely usable".
- 1440p native at full max with RT holds over 60 FPS on both cards, so upscaling is optional at 1440p; 4K needs upscaling, lower settings or both.
- High preset still looks good; not a badly optimized game, unlike many UE5 releases.

## Relevance to the build

- **RX 9070 XT at 1440p:** 64 FPS native at full max with RT, 99-126 FPS with FSR 4 Balanced. Another game where the 9070 XT matches or beats the 5070 Ti, which costs ~48% more in Brazil; supports the 9070 XT over the 5070 Ti.
- **Lower tiers (9070 GRE, 9060 XT) were not tested.** With 64 FPS native max on a 9070 XT, a 9070 GRE should need Balanced upscaling or the High preset for 60+ at 1440p (inference from general relative performance).
- DLSS keeps a small image-quality edge over FSR 4 here.
