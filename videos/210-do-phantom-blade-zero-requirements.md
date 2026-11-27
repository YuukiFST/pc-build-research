# 210 · Daniel Owen: Phantom Blade Zero PC system requirements

- **Channel:** Daniel Owen
- **Title:** Phantom Blade Zero PC System Requirements Analysis
- **URL:** https://www.youtube.com/watch?v=dpH61S5-1ok
- **Date:** 2026-08-14 (17 min)
- **Transcript:** `sources/transcripts/20260814_phantom-blade-zero-pc-system-requirements-analysis_dpH61S5-1ok/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; the chart is on screen and only partly read aloud.
- **Sponsor:** none spoken.
- No benchmark: an analysis of the official requirements (Steam and the developer's site), plus an 11-minute PS5 gameplay trailer that appears to run at 60 FPS with heavy upscaling and some pop-in. Unreal Engine 5 action game, release 28 October 2026. Supports DLSS 4.5. The developers publicly promised low-end and Steam Deck optimization, citing rising hardware prices.

## Official requirements (as spoken)

| Tier | Target | CPU | GPU | VRAM | RAM |
|---|---|---|---|---|---|
| Minimum | 1080p 30, upscaling on | Ryzen 5 3600 / Core i7-8700K | GTX 1660 6GB / RX 5500 XT 8GB | 6-8 GB | not spoken |
| Recommended | 1440p 60, upscaling on | Ryzen 5 5600X / Core i5-10600K | RTX 3060 Ti 8GB / RX 6700 XT 12GB | 8 GB | 16 GB |
| Ray tracing recommended (developer site) | 1080p 60, upscaling on | not spoken | RTX 5060 (others not spoken) | not spoken | not spoken |
| Path tracing recommended (developer site) | 4K 60, upscaling on | not spoken | RTX 5080 | not spoken | not spoken |

- No graphics preset and no upscaling level is stated on any tier.

## Relative performance used (TechPowerUp chart, GTX 1660 = 100%)

| GPU | Spoken figure |
|---|---|
| RTX 3050 8GB | 102% |
| RX 5500 XT | 88% |
| RTX 2060 | +32% |
| RTX 2070 | +50% |
| RTX 3060 | +66% |
| RTX 5050 | +89% |
| RTX 3060 Ti | 215% (+115%) |
| RTX 5060 vs RTX 3060 Ti | about +11% |

## CPU prices and dates spoken

| CPU | Year | Launch price | Note |
|---|---|---|---|
| Ryzen 5 3600 | 2019 | about $200 | 6 cores / 12 threads, near PS5 CPU gaming performance |
| Ryzen 5 5600X | 2020 | $299 | 6 cores / 12 threads; sold a little over $100 for a long time |

## Creator's conclusions

- The minimum tier likely means lowest settings with upscaling; with the 1660 faster than the 5500 XT, the experience may be 30-40 FPS with dips into the 20s.
- The recommended tier likely matches the PS5 trailer's settings, somewhere between medium and high; the upscaling level may be dynamic resolution.
- The requirements are not very informative without presets and upscaling levels. Path tracing at 4K is probably Performance upscaling, which looks good with DLSS 4.5.
- AMD lags in ray tracing this generation; the 3060 Ti is probably weak for the RT mode.
- The developers' focus on low-end hardware is a good sign; the PS5 trailer shows a small stutter. He wants to benchmark it at launch.

## Relevance to the build

- **RX 9060 XT 16GB / 9070 GRE / 9070 XT:** all sit well above the RTX 3060 Ti / RX 6700 XT recommended tier (general knowledge), so 1440p 60 with upscaling, and likely 1080p native, should be easy without RT (inference).
- **Ray and path tracing:** listed GPUs are Nvidia only (RTX 5060 for RT 1080p 60, RTX 5080 for PT 4K 60). AMD RT performance in this game is untested.
- **CPU:** the recommended Ryzen 5 5600X is met by the AM4 budget pick's tier (Ryzen 5 5600, slightly slower; general knowledge) and exceeded by the Ryzen 5 7600.
- Requirements only; a launch benchmark is still needed.
