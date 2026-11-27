# 237 · Daniel Owen: Subnautica 2 system requirements analysis

- **Channel:** Daniel Owen
- **Title:** Subnautica 2 PC System Requirements Analysis
- **URL:** https://www.youtube.com/watch?v=b_NlC-SFTZY
- **Date:** 2026-05-03 (13 min), before the early-access launch
- **Transcript:** `sources/transcripts/20260503_subnautica-2-pc-system-requirements-analysis_b_NlC-SFTZY/`
- **Captions:** auto-generated (`en-orig`). Only spoken values appear below; the chart is on screen, so the minimum and recommended CPUs and storage are not spoken.
- **Sponsor:** none spoken.
- No benchmark: an analysis of the official chart against the TechPowerUp relative performance chart. Unreal Engine 5. Measured performance: see video 233.

## Official requirements (spoken)

| Tier | Target | Nvidia | AMD | VRAM | System RAM | CPU |
|---|---|---|---|---|---|---|
| Minimum | 1080p Low, 30 FPS | GTX 1660 | RX 5500 XT | 6 GB | 12 GB | not spoken |
| Recommended | 1440p Medium, 60 FPS | RTX 3070 | RX 6700 XT | not spoken | 16 GB | not spoken |
| Ultra (1440p) | 1440p High, 60 FPS | RTX 4070 | RX 6900 XT | 12 GB | 32 GB | not spoken |
| 4K | 4K High, 60 FPS | RTX 5070 Ti | RX 7900 XTX | 16 GB | not spoken | Ryzen 7 7900X3D or Core i9-14900K ("7900X 3D", as captioned) |

- The chart does not mention upscaling; Owen suspects some (DLSS, FSR, TSR or XeSS) may be hidden, as in many UE5 charts (e.g. 1440p Medium with DLSS Quality, under 1080p internal).
- The first Subnautica ran on integrated graphics and an old Intel CPU.

## Owen's TechPowerUp comparisons

| Comparison | Spoken result |
|---|---|
| RX 5500 XT vs GTX 1660 | 88% (1660 slightly faster) |
| Near the minimum | GTX 1650 Super, RX 6500 XT, RX 580, GTX 1060 6GB "not too far off"; GTX 1070, GTX 1660 Super a little faster; RTX 3050 in the ballpark |
| RX 6700 XT vs GTX 1660 | a little more than 2x |
| RTX 3070 vs RX 6700 XT | 3070 faster, within about 16%; less VRAM |
| Minimum to recommended | expected 250-300% for 2x FPS plus resolution and settings; the chart asks a bit more than 2x |
| 1080p 60 FPS (his estimate, at least Low) | about 2x the 1660: RTX 5050, Arc B580, RTX 2080, maybe RTX 2070 Super |
| RTX 4070 vs RTX 3070 | about +30%, reasonable for Medium to High (Medium may cut Lumen or Nanite) |
| RTX 4070 vs RX 6900 XT | close |
| RTX 5060 Ti 8GB vs RTX 4070 | a little weaker, ballpark; may struggle against the 12 GB VRAM call-out |
| RTX 5070 Ti vs RTX 4070 | +43% |
| RX 7900 XTX vs RTX 5070 Ti | within a few percent outside heavy RT |
| Recommended spec vs PS5 | "a little more powerful" |

## Creator's conclusions

- GPU pairings and the steps between tiers mostly make sense.
- Likely overstated: 32 GB of system RAM (rarely needed past 16 GB) and the CPUs; a 7900X3D or 14900K for 4K 60 FPS is "a bit of nonsense", since resolution adds little CPU load. Charts often pair a GPU with whatever CPU sat in the test PC.
- Players of the first game on old PCs will likely need an upgrade.
- News: Unknown Worlds confirmed Krafton still co-publishes Subnautica 2.

## Relevance to the build

- **9060 XT 16 GB tier:** video 234 puts it at about RTX 3070 Ti level, so it meets the RTX 3070 / RX 6700 XT recommended tier (1440p Medium 60) and its 16 GB covers the 12 GB High call-out; GPU power for 1440p High (RTX 4070) is short (inference). Video 233 measured about 60 FPS at 1440p Medium native on the RTX 5060 Ti 16 GB.
- **9070 GRE (12 GB):** at about RTX 4070 class or better (general knowledge), it meets the 1440p High tier and its 12 GB call-out exactly. The 9070 XT exceeds it, and is near the 4K tier's 5070 Ti.
- **System RAM:** 32 GB is asked for 1440p High; Owen doubts it. The build's RAM size should be checked against it (inference).
- **CPU:** Owen says the 4K CPU call-out is overstated; the Ryzen 5 7600 is not checked against the chart, since the minimum and recommended CPUs are not spoken.
- Measured data: see video 233.
