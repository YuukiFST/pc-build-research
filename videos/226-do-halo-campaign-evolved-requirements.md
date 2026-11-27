# 226 · Daniel Owen: Halo: Campaign Evolved system requirements

- **Channel:** Daniel Owen
- **Title:** Halo is UE5 now... Campaign Evolved PC System Requirements Analysis (correction in pinned comment)
- **URL:** https://www.youtube.com/watch?v=2OAWJcQd8SA
- **Date:** 2026-06-08 (13 min)
- **Transcript:** `sources/transcripts/20260608_halo-is-ue5-now-campaign-evolved-pc-system-require_2OAWJcQd8SA/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; the official chart is on screen and some cells (most CPUs) are not read aloud. The RX 9070 is captioned "970".
- **Correction pending:** the title says a correction sits in the pinned comment. Comments are not in the transcript and were not read, so the error it fixes is unknown; treat every value below with that caveat.
- **Sponsor:** PlayTracker (skipped).
- A reading of the official chart before launch, not a benchmark. Measured results: video 218 (many GPUs) and video 217 (RX 9070 XT vs RTX 5070 Ti).

## Game

- Remake of the Halo campaign on Unreal Engine 5, by the developers of the Oblivion Remastered UE5 makeover. No PvP multiplayer; online co-op.
- Ray tracing is listed on the Xbox store. UE5 Lumen has a software mode and a hardware RT mode; the chart does not say which tier uses which. Every GPU listed supports hardware RT, but the creator expects hardware RT to be off at the lower presets.
- **Upscaling caveat:** the chart does not say whether its targets use upscaling. In Oblivion Remastered (same developer, creator quoting a quick search) the presets set the render scale:

| Oblivion Remastered preset | Upscaling built in |
|---|---|
| Low | ~Performance |
| Medium | ~Quality |
| High | 71-77% of native |
| Ultra | ~native |

- Video 218 later found the Halo menu names upscaling levels "Ultra/High/Medium/Low" (Quality/Balanced/Performance/Ultra Performance), separate from the graphics preset.

## Official requirements (as spoken)

| Tier | Target | GPU | VRAM (of listed cards) | CPU | RAM |
|---|---|---|---|---|---|
| Minimum | 1080p 60 FPS, Low | RTX 2060 Super / RX 6600 / Arc A580 | 8 GB | Ryzen 5 3600 | 16 GB |
| Recommended | 1440p 60 FPS, Medium | RTX 3070 / RX 7600 XT | 8 GB (3070) | not spoken | 16 GB |
| High | 4K 60 FPS, High | RTX 3080 Ti / RX 9070 (captioned "970") | 12 GB (3080 Ti) | not spoken | 32 GB |
| Ultra | 4K 60 FPS, Ultra | RTX 4080 | not spoken | Core i9-13900K | 32 GB |

- Storage: 100 GB SSD.
- RAM: 32 GB is listed for 4K High/Ultra, 16 GB for Low/Medium at 1080p/1440p. The creator thinks 16 GB may still be enough at 4K and that 32 GB just reflects the heavier test systems.

## Creator's GPU comparisons (TechPowerUp relative performance)

| Comparison | Gap spoken |
|---|---|
| Arc A580, RX 6600 vs RTX 2060 Super | about equal (2060 Super pulls ahead with hardware RT) |
| RX 7600 XT vs RTX 2060 Super | ~37% faster |
| RTX 3070 vs RTX 2060 Super | ~72% faster |
| RX 7600 XT vs RTX 3070 | 79% of the 3070 |
| RTX 3080 Ti vs RTX 3070 | 40% faster |
| RX 9070 vs RTX 3080 Ti | ~13% faster |
| RTX 4080 vs RX 9070 tier (Ultra over High) | another 34% |

- RTX 2060 Super: 8 GB, 2019. The creator calls the 3070 / 7600 XT pairing "weird" given the gap.
- The 3080 Ti is closer to an RX 6800 XT / 6900 XT in raster; pairing it with a 9070 hints at hardware RT in the High tier (creator's guess).

## Creator's conclusions

- The CPU column is overstated: resolution adds little CPU load, so if a Ryzen 5 3600 (about PS5-class CPU) holds 60 FPS at Low, a Core i9-13900K should not be needed for 60 FPS at Ultra. Studios tend to list whole test systems.
- Expect the targets to include upscaling, as in Oblivion Remastered, but this is unconfirmed.
- 8 GB cards are listed up to 1440p Medium; 12 GB appears at 4K High.

## Relevance to the build

- **1440p Medium 60 FPS** needs an RTX 3070 / RX 7600 XT per the chart; the RX 9060 XT 16GB and RX 9070 GRE sit above that (inference from general relative performance). Video 218 measured the 9060 XT at 70s-80s FPS at 1440p high + FSR 4 Quality.
- **4K High 60 FPS** lists the RX 9070, so the 9070 / 9070 XT tier is overkill at 1440p by this chart; video 217 has the 9070 XT measured.
- CPU: the creator argues a Ryzen 5 3600-class CPU is enough for 60 FPS, so the Ryzen 5 5600 / 7600 picks are not challenged (inference; no CPU test here).
- RAM: 16 GB is the official figure up to 1440p; 32 GB only at 4K.
- The pinned correction was not read; check it before relying on a single cell.
