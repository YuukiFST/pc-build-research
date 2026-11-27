# 203 · Daniel Owen: Gears of War: E-Day official PC system requirements

- **Channel:** Daniel Owen
- **Title:** Gears of War: E-Day PC System Requirements Analysis
- **URL:** https://www.youtube.com/watch?v=YsDJdknk93o
- **Date:** 2026-09-18 (14 min)
- **Transcript:** `sources/transcripts/20260918_gears-of-war-e-day-pc-system-requirements-analys_YsDJdknk93o/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below.
- **Sponsor:** none spoken.
- Commentary on the official requirements chart, checked against the creator's own open beta tests (videos 211 and 212) and TechPowerUp's relative performance chart. **No new benchmark is run.**

## Release dates

| Event | Date |
|---|---|
| Pre-install | 2026-09-29 |
| Early access (more expensive edition, per the creator) | 2026-10-01 |
| Full launch | 2026-10-06 |

## Official system requirements

All tiers target 60 FPS **with DLSS, FSR, TSR or XeSS upscaling enabled**. The creator is "pretty certain" they assume the game's dynamic resolution scaling (DRS), which the game turns on by default, so the chart does not say how much upscaling each GPU needs.
Graphics cards without hardware ray tracing are not supported: the game always runs hardware Lumen.

| Tier | Preset, output | CPU | GPU | VRAM | RAM |
|---|---|---|---|---|---|
| Minimum | Medium, 1080p 60 FPS | Ryzen 5 2600X (Intel part not spoken) | RTX 5050, RTX 2060, RX 6600, RX 9060 (non-XT, an OEM-only card) | 6 GB | 12 GB |
| Recommended | High, 1440p 60 FPS | Ryzen 5 5600 or Intel i5 (captioned "i51600 K"; the model is unclear) | RTX 5060, RTX 3060 Ti, RX 6700 XT, RX 9060 XT | 8 GB | 16 GB |
| Ultra | Ultra (not Ludicrous), 4K 60 FPS | Ryzen 7 7800X3D (captioned "7,800x 3D") | RTX 5070 Ti, RX 7900 XT | 12 GB | 16 GB |

## Relative GPU performance quoted from TechPowerUp

| Comparison | Spoken result |
|---|---|
| RTX 2060 vs RTX 5050 | 2060 reaches 70% of the 5050 on average |
| RX 6600 vs RTX 2060 | 6600 a bit faster, not always with ray tracing |
| RTX 3060 vs RTX 5050 | 3060 a little short of the 5050, above the 6600 and 2060 |
| RX 9060 XT vs RTX 5060 | 9060 XT a little faster, "not a ton" |
| RTX 3060 Ti vs RTX 5060 | 3060 Ti a little weaker |
| RTX 5070 Ti vs RX 7900 XT | 5070 Ti a bit faster, not "worlds apart" |
| RX 9070 XT, RX 7900 XTX, RTX 4070 Ti Super, RX 9070 | "similar ballpark" to the Ultra tier, the 9070 "not too far off" |

## Open beta results recalled (from videos 211 and 212)

| System | Settings | FPS |
|---|---|---|
| RTX 5070 Ti | 1440p native, maximum settings | below 30 |
| RTX 5070 Ti | 1440p native, minimum settings | 105 |
| RTX 5070 Ti | Maximum settings with upscaling | almost 60 |
| RTX 3060 + Ryzen 5 5600X | 1080p Medium, native DLAA | about 45 |
| RTX 3060 + Ryzen 5 5600X | 1080p Medium, DLSS Quality | about 60 |
| RX 9070 XT, RTX 5070 Ti | 1440p Ultra, DLSS/FSR Balanced | around 100, close; the 9070 XT sometimes ahead |
| RX 9070 XT, RTX 5070 Ti | 1440p Ultra, native | closer to 60 |

## Creator's conclusions

- Requirements based on DRS are uninformative: "60 FPS at 1440p" could mean 720p internal (50%) or nearly native.
- The Ryzen 5 5600 for 60 FPS is no joke: the 5600X was already stressed to hold 60 FPS in the beta. He doubts the Ryzen 5 2600X holds 60 FPS at 1080p Medium unless the final release is better optimized for the CPU.
- The 7800X3D for 4K Ultra 60 FPS is probably overstated, since resolution barely loads the CPU; high frame rates may need such a CPU, though.
- The Ultra 4K 60 FPS tier probably needs Balanced or Performance upscaling on a 5070 Ti, based on his 1440p numbers (inference by the creator; 4K was not tested).
- The beta may not match the final release.

## Relevance to the build

- The **RX 9060 XT 16GB** sits in the Recommended tier (High, 1440p output, 60 FPS with upscaling); the RX 9070 GRE and 9070 XT sit at or near the Ultra tier.
- The CPU, not the GPU, is the likely limit: the Recommended tier names the Ryzen 5 5600, the AM4 budget pick, and the creator saw the 5600X struggle to hold 60 FPS (video 212). The Ryzen 5 7600 was not tested; that it sits between the 5600X and the 9800X3D here is inference.
- 8 GB VRAM is listed for High at 1440p; the picks all carry 12-16 GB.
- See video 211 for the 9070 XT vs 5070 Ti numbers per preset and video 212 for the CPU limits.
