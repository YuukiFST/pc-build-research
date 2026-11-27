# 201 · Daniel Owen: Control Resonant system requirements (September 2026)

- **Channel:** Daniel Owen
- **Title:** CONTROL Resonant PC System Requirements Analysis
- **URL:** https://www.youtube.com/watch?v=Jvg6sDzf1L0
- **Date:** 2026-09-10 (15 min)
- **Transcript:** `sources/transcripts/20260910_control-resonant-pc-system-requirements-analysis_Jvg6sDzf1L0/`
- **Captions:** auto-generated (`en-orig`). The CPU in the 1080p column is captioned "Horizon 5 3500" (read as Ryzen 5 3500, but the captions mangle it). Only spoken numbers appear below; the official chart is on screen and some cells (RAM, storage, some CPUs) are not read aloud.
- **Sponsor:** none spoken.
- A reading of Remedy's official chart before launch, not a benchmark. Earlier requirements video: 227 (June 2026). Measured results: videos 205, 204 and 199.

## Game

- Release: 2026-09-24. Remedy's Northlight engine (not Unreal Engine 5).
- Upscaling: DLSS 4.5 (with Ray Reconstruction), FSR 4.1, frame generation; the chart's FPS targets use no frame generation. Also HDR and ultrawide support.
- The chart pairs each output resolution with an upscaling level: 1080p Quality, 1440p Balanced, 4K Performance. The creator calls these the right levels per resolution.

## Official requirements (as spoken)

| Tier | Output, upscaling | Target | Preset, RT | GPU | VRAM | CPU |
|---|---|---|---|---|---|---|
| Minimum | 1080p, Quality (720p internal) | 30 FPS | Low, RT off | GTX 1070 / RX 5600 XT / Arc A580 | 6 GB | captioned "Horizon 5 3500" |
| Recommended | 1440p, Balanced | 60 FPS | Medium, RT off | RTX 3060 Ti / RX 6700 XT / Arc B580 | 8 GB | Ryzen 7 3700X |
| High | 4K, Performance | 60 FPS | High (likely the top raster preset), RT off | RTX 3080 / RX 6800 XT | 10 GB | not spoken |
| RT minimum | 1080p, Quality | 30 FPS | Low, RT Low | RTX 2060 Super / RX 6600 / Arc A580 | not spoken | not spoken |
| RT recommended | 1440p, Balanced | 60 FPS | Medium, RT Medium | RTX 4070 Ti / RX 9070 | 10 GB | not spoken |
| Path tracing | 4K, Performance | 60 FPS | High, RT High (taken as path tracing) | RTX 5080 | 12 GB | not spoken |

- CPU: a Ryzen 7 3700X (8 cores, 16 threads, July 2019, a little over US$300 at launch) is enough for at least 60 FPS even at maximum settings with path tracing, per the chart.

## Creator's GPU comparisons (TechPowerUp relative performance, average across games)

| Comparison | Gap spoken |
|---|---|
| RX 5600 XT vs GTX 1070 | within ~9% |
| Arc A580 vs GTX 1070 | A580 ~24% faster |
| RTX 3060 Ti vs GTX 1070 | not quite double |
| RTX 5060 vs RTX 3060 Ti | within ~11% ("barely faster") |
| RTX 3080 vs RTX 3060 Ti (High 4K vs Recommended) | ~44% more |
| RTX 5070 vs RTX 3080 | ~14% faster |
| RTX 4070 Ti vs RTX 3060 Ti (RT Medium cost) | ~66% more; "60 to 80%" with the RX 9070 |
| RTX 5080 vs RTX 3080 (path tracing cost) | 69% more ("about 70%") |

| Card mentioned | Spoken facts |
|---|---|
| GTX 1070 | 8 GB, 2016, US$379 |
| RTX 3060 Ti | December 2020, US$400 |
| RTX 3080 | 10 GB, September 2020, US$700 launch, ~US$1,400 during the crypto boom |

- VRAM cost of RT: RT Medium adds 2 GB to the requirement (8 to 10 GB at 1440p Medium), and path tracing 2 GB (10 to 12 GB at 4K High).
- Cards in the RTX 3080 class per the creator: RTX 4070, RX 6950 XT, RTX 4070 Super, RTX 3080 Ti, RTX 3090. The RX 9070 is "more powerful" than the RTX 4070 Ti.

## Creator's conclusions

- Likes the chart: it states the upscaling level and the CPU demands are modest, unlike the CPU-heavy Unreal Engine 5 game he just tested (The Blood of Dawnwalker).
- Based on Alan Wake 2, Remedy's Low and Medium presets may still look very good; do not judge by preset names.
- RT Medium costs about 60-80% more GPU; path tracing about 70% more. Steam Deck support is a target but unproven.

## Relevance to the build

- **Raster at 1440p:** the recommended tier (RX 6700 XT, 8 GB) targets 60 FPS at Medium with Balanced upscaling, so the RX 9060 XT 16GB and RX 9070 GRE sit above it (inference from general relative performance; video 205 measures the 9060 XT).
- **RT at 1440p:** the RX 9070 is the official AMD card for 60 FPS at RT Medium with Balanced upscaling, so the RX 9070 GRE is below that line (inference). Video 199 measures the 9070 XT at 81 FPS there.
- 10 GB VRAM for RT Medium; 12 GB for path tracing. The 9070 GRE's 12 GB fits both (path tracing is Nvidia only anyway, video 205).
- CPU: the chart asks for no more than a Ryzen 7 3700X for 60 FPS; video 204 shows a Ryzen 5 5600X becoming the limit near 60-70 FPS.
