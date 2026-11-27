# 239 · Daniel Owen: Assassin's Creed Black Flag Resynced requirements

- **Channel:** Daniel Owen
- **Title:** Assassin's Creed Black Flag Resynced PC System Requirements Analysis
- **URL:** https://www.youtube.com/watch?v=aoQsLrav4bc
- **Date:** 2026-04-23 (19 min)
- **Transcript:** `sources/transcripts/20260423_assassin-s-creed-black-flag-resynced-pc-system-req_aoQsLrav4bc/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; the chart is on screen. "560" and "560 Ti" in the captions are most likely the RTX 5060 and 5060 Ti; XeSS 3 is captioned "XCS S3".
- **Sponsor:** none spoken.
- No benchmark: requirements analysis of the remake, launching 9 July 2026 on PC. Rebuilt on the latest Ubisoft Anvil engine (as in Assassin's Creed Shadows), with RT global illumination and reflections, a software/precomputed lighting fallback for GPUs without hardware RT, micro-polygon geometry (Nanite-like), new water, time of day and weather. Consoles have 60 FPS modes but drop below 60 with RT features raised. The measured benchmark of the same game is video 221.

## Requirements (as spoken; every tier uses upscaling)

| Tier | Target | Upscaling | RT | CPU | GPU |
|---|---|---|---|---|---|
| Minimum | 1080p 30, low | Balanced | standard* (software fallback) | Core i7-8700K / Ryzen 5 3600 | GTX 1660, RX 5500 XT, Arc A580 |
| Recommended | 1080p 60, medium | Balanced | standard (hardware) | Core i5-10600K / Ryzen 5 3600 | RTX 3060 12GB, RX 6600 XT 8GB, Arc B580 |
| High | 1440p 60, high | Quality | standard | Core i5-11600K / Ryzen 5 5600X | RTX 3080 10GB, RX 6800 XT 16GB |
| Extreme | 4K 60, ultra | Quality | extended (adds RT reflections) | not spoken | RTX 4090, RX 7900 XTX 24GB |

- RAM and VRAM per tier are not spoken. Storage: 65 GB, SSD required.
- Also listed: handheld presets, ultrawide, HDR, built-in benchmark, DLSS 4.5, FSR 4, XeSS 3.

## Relative performance used (TechPowerUp chart, on screen)

| Comparison | Spoken figure |
|---|---|
| RX 5500 XT vs GTX 1660 | about 88% |
| Arc A580 vs GTX 1660 | about +43% |
| RTX 3060 12GB / RX 6600 XT vs GTX 1660 | "60-something" percent faster |
| Arc B580 vs RTX 3060 | about +17% |
| RX 9070 vs RTX 3080 | about +26% |
| RTX 4090 vs RX 7900 XTX | about +30% (raster; more with RT) |
| RTX 3060 Ti vs RTX 3060 (Shadows comparison) | about +30% |

- Same tier as the RTX 3060 / B580, per Owen: RTX 5050, RTX 2080, RX 7600, RTX 2070 Super, GTX 1080 Ti, Arc A770; a bit lower, RTX 2070 and RX 6600. RTX 3050 sits nearer the minimum; GTX 1080 "doing okay"; RTX 2060 a bit short.
- Between the RTX 3060 and RTX 3080: RTX 2080 Ti, RTX 5060 (captioned "560"), RX 9060 XT, RTX 3070 Ti, RTX 5060 Ti (captioned "560 Ti").
- Near the RTX 3080: RTX 4070, 4070 Super, 3080 Ti, 3090, 5070, 4070 Ti, RX 7800 XT, RX 6800 XT.
- Near the RX 7900 XTX: RX 9070 XT, RTX 5070 Ti, 4080, 4080 Super, 5080. The 4070 Ti, 9070 and 9070 XT sit between the 3080 and the 7900 XTX.
- The RTX 3080 launched in 2020 (about 6 years old); the 7900 XTX at the end of 2022.

## Comparison with Assassin's Creed Shadows requirements

| Item | Shadows | Black Flag Resynced |
|---|---|---|
| 1080p 60 medium GPU | RTX 3060 Ti, RX 6700 XT | RTX 3060, RX 6600 XT |
| Storage | more than 65 GB (figure not spoken) | 65 GB |

## Creator's conclusions

- The minimum cards probably average nearer 40 FPS than 30, since the step to the 1080p 60 tier is only about +60% while doubling FPS and raising settings.
- The 8700K may fall short of 60 FPS; the 3600 is listed for both 30 and 60.
- 10 GB looks fine at 1440p high; unclear whether 8 GB is.
- The 6800 XT pairing with the 3080 suggests the standard RT is not very demanding; the 6800 XT lacks FSR 4.
- The 4090 / 7900 XTX pairing is odd with heavy RT; at 4K he would use Balanced or Performance with DLSS 4 / FSR 4 and slightly lower RT.
- On paper the game looks lighter than Shadows. He plans launch benchmarks.

## Spec vs measured (video 221, RX 9070 XT and RTX 5070 Ti, Ryzen 7 9800X3D)

| Spec tier | Spec GPU | Measured on 9070 XT (video 221) | Match |
|---|---|---|---|
| 1440p 60 high, standard RT, Quality | RTX 3080 / RX 6800 XT | 1440p High, RT Standard: 89 native, 126 Balanced | 9070 XT is well above the 3080 class and beats 60 even native; consistent, spec conservative for this card |
| 4K 60 ultra, extended RT, Quality | RTX 4090 / RX 7900 XTX | 4K Ultra High, RT Extended: 40 native, 92 Performance (5070 Ti: 41, 85) | Quality was not tested; 60 at 4K Quality on a card near the 7900 XTX is plausible between those two results (inference) |

- Both measured cards sit in the 7900 XTX tier on Owen's chart, so the measured FPS fit the spec. Whether the chart's "ultra" equals the game's "Ultra High" preset is not stated (uncertain).
- No 1080p test and no lower-tier card were measured, so the 1080p tiers stay unchecked.

## Relevance to the build

- **RX 9060 XT 16GB:** sits between the 1080p 60 medium tier (RTX 3060 / B580) and the 1440p 60 high tier (RTX 3080) on Owen's chart reading; 1080p 60 medium-to-high and 1440p medium with upscaling are likely (inference).
- **RX 9070 GRE / 9070:** the RX 9070 is about 26% above the 1440p 60 high card (RTX 3080), so 1440p high at 60+ with Quality upscaling fits this tier (inference from the spec).
- **RX 9070 XT:** measured 64-89 FPS native at 1440p max/High with RT (video 221); spec and benchmark agree that 1440p 60 does not need this card.
- **CPU:** the 1440p tier asks for a Ryzen 5 5600X; a Ryzen 5 5600 or 7600 covers it (general knowledge). VRAM looks light on paper (a 10 GB card at 1440p high).
