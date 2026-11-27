# 206 · Daniel Owen: Fable PC system requirements

- **Channel:** Daniel Owen
- **Title:** Fable PC System Requirements Analysis
- **URL:** https://www.youtube.com/watch?v=gXshvS0Loqo
- **Date:** 2026-08-29 (14 min)
- **Transcript:** `sources/transcripts/20260829_fable-pc-system-requirements-analysis_gXshvS0Loqo/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; the requirements chart is on screen and only partly read aloud.
- **Sponsor:** none spoken.
- No benchmark: an analysis of the official requirements, with a work-in-progress clip of the medium preset. Release February 2027 ("February of next year"). Playground Games' own engine (the Forza engine), not Unreal Engine 5.

## Official requirements (as spoken)

| Tier | Target | CPU | GPU | VRAM | RAM |
|---|---|---|---|---|---|
| Minimum | 1080p 30 FPS, low | Ryzen 5 2600 / Core i7-6850K | RTX 2060, RX 6600, Arc A580, RTX 5050 (captioned "50/50" once) | 6 GB | 12 GB |
| Recommended | 1440p 30 or 1200p 60, medium | Ryzen 5 5600 / Core i5-11600KF | RTX 5060 (captioned "560"), RTX 3060 Ti, RX 9060 XT (captioned "960 XT"), RX 6700 XT | 8 GB | 16 GB |
| High | 1440p 60, high | stepped up (CPU names not spoken) | RTX 5070, RTX 3080 Ti, RX 9070 (captioned "970"), RX 7900 XT | 12 GB | 16 GB |
| Ultra | 4K 60, ultra | stepped up (CPU names not spoken) | RTX 5080, RTX 4080 (no AMD GPU listed) | 16 GB | 16 GB |

- Upscaling is not mentioned in the chart.

## Relative performance used (TechPowerUp chart, on screen)

| Comparison | Spoken figure |
|---|---|
| RX 6600 vs RTX 2060 | +11% |
| Arc A580 vs RTX 2060 | about equal |
| RTX 5050 vs RTX 2060 | +43% (so ~43 FPS where the 2060 gets 30; Owen expects 40-45) |
| RTX 3060 Ti vs RTX 2060 | +63% |
| RTX 5060 vs RTX 3060 Ti | within 11% |
| RX 9060 XT vs RTX 3060 Ti | about +15% |
| RTX 3080 Ti vs RTX 3060 Ti | about +60% |
| RTX 5070 vs RTX 3060 Ti | about +65% |
| RTX 3080 Ti vs RTX 5070 | 97% |
| RX 9070 vs RTX 5070 | about +10% |
| RX 7900 XT vs RTX 5070 | +13% |
| RTX 4080 vs RTX 5070 | about +31% |
| RTX 5080 vs RTX 5070 | about +48% |

- RTX 2060: January 2019, about $350 launch price, 6 GB.
- Resolution math: 1200/1440 is about 83% per axis (about 69% of the pixels); DLSS/FSR Quality is about 67% per axis.

## Creator's conclusions

- The RTX 5050 does not fit the minimum tier; Owen thinks the publisher put the lowest RTX 50 card in every column.
- "1440p 30 or 1200p 60" reads as: the recommended GPUs miss 60 FPS at native 1440p medium but reach it at about 83% resolution scale, so Quality upscaling should do better. Native 1440p is likely well above 30.
- A 2060-to-3060 Ti step (+63%) cannot double the frame rate, so the minimum tier may run nearer 40 FPS than 30.
- The CPU steps up with resolution, which he thinks overstates the requirement, unless high/ultra raise crowd density or add CPU-heavy ray tracing.
- The 12 GB VRAM jump at high may reflect a VRAM-hungry engine, as in Forza Horizon 6's high settings. Ultra may involve ray tracing, since no AMD GPU is listed.
- Asking only 16 GB RAM even for 4K ultra is welcome given RAM prices.
- The medium preset looks fine but not impressive.

## Relevance to the build

- **RX 9060 XT 16GB:** recommended tier (1200p 60 / 1440p 30 medium). At 1080p medium, 60 FPS should hold (inference from the requirement).
- **RX 9070 GRE 12GB:** sits between the 9060 XT and the 9070 (general knowledge), so 1440p high near 60 is likely, upscaled at worst (inference); it meets the 12 GB VRAM line exactly.
- **RX 9070 / 9070 XT:** the 9070 is named for 1440p 60 high. No AMD GPU appears for 4K ultra.
- **CPU:** a Ryzen 5 5600 is enough for 60 FPS at medium; the Ryzen 5 7600 exceeds it (general knowledge). Owen doubts the higher CPU tiers.
- Requirements only; revisit with a performance video after the February 2027 launch.
