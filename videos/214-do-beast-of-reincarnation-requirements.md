# 214 · Daniel Owen: Beast of Reincarnation system requirements (revised)

- **Channel:** Daniel Owen
- **Title:** They "fixed" it!!! Beast of Reincarnation PC System Requirements Analysis
- **URL:** https://www.youtube.com/watch?v=h8vQ3TdSSu4
- **Date:** 2026-08-01 (15 min)
- **Transcript:** `sources/transcripts/20260801_they-fixed-it-beast-of-reincarnation-pc-system-req_h8vQ3TdSSu4/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; the spec sheet is on screen and parts the creator does not read (storage, OS, any VRAM line) are not recorded.
- **Sponsor:** none spoken.
- Pre-launch analysis, no benchmarks. The measured performance is in video 213, which found the requirements overstated.
- Game Freak's "team B" project, built on Unreal Engine 5 with outside contractor studios.

## Official requirements

The publisher first posted a spec sheet with errors, then replaced it and said the new specs "are correct", while warning that testing cannot cover every configuration.

| Tier | Version | Target | Nvidia GPU | AMD GPU | Intel CPU | AMD CPU | RAM |
|---|---|---|---|---|---|---|---|
| Minimum | original | 1080p 30 FPS, low, Performance upscaling | "RTX 1070 Ti" (it is a GTX) | not spoken | Core i7-10700K | "Ryzen 5 5500X" (does not exist; the creator assumes the 5500) | 24 GB |
| Minimum | revised | 1080p **40 FPS**, low, Performance upscaling, down to FSR 1 Performance | GTX 1070 | RX 580 8 GB | Core i5-8400 | Ryzen 5 3600 | 16 GB |
| Recommended | original | not restated | "RTX 4060 16 GB" (does not exist; 4060 is 8 GB, maybe the 4060 Ti 16 GB) | RX 6900 XT | Core i5-14600K | Ryzen 9 5900X | 32 GB |
| Recommended | revised | 1080p 60 FPS, **medium**, DLSS or FSR 3 **Performance** (540p internal) | RTX 3060 12 GB | RX 6700 XT | Core i7-12700K | Ryzen 7 5800X | 16 GB |

- Launch: 00:00 UTC on 2026-08-04 (Steam listed August 3).

## Relative GPU performance quoted (TechPowerUp chart)

| GPU | Position |
|---|---|
| RTX 3060 | baseline (100%); launched January 2021, available end of February |
| GTX 1080 Ti, RX 6600 XT, RTX 2070 Super, RTX 2080, RTX 4060 | "same general ballpark" as the 3060 |
| RX 6700 XT | "almost 30%" faster than the 3060 |
| GTX 1070 | 69% of the 3060; launched 2016 at US$379 |
| RX 580 | "noticeably less" than the GTX 1070 (no number) |

## Creator's conclusions

- The revised sheet is less nonsensical but still "very concerning": Performance upscaling to 1080p at medium on a 3060 is unusual; in his testing the 3060 usually needs Quality upscaling for 1080p 60 at medium.
- The mismatch 3060 vs 6700 XT (instead of the closer 6600 XT) may mean **8 GB GPUs struggle even at medium 1080p**, or that medium uses hardware Lumen (RDNA 2 is weak at RT), or that the pairing is just careless. Labelled speculation by the creator.
- Minimum pairs a stronger Nvidia with a weaker AMD card, the opposite of recommended, so no clear vendor lean.
- Claiming 40 FPS instead of the usual 30 suggests real playtesting.
- Unreal Engine 5 can be CPU-heavy in NPC-dense scenes; he hopes a Ryzen 5 5600X still reaches 60 FPS. RAM dropping from 32 GB to 16 GB is welcome given current RAM prices.

## Relevance to the build

- Superseded by measurement: video 213 shows the RTX 3060 at 60-70 FPS **native** 1080p medium and a 5060 Ti 16 GB at 80-100 FPS at 1440p highest with RT and DLSS Quality. Treat the official sheet as overstated for GPUs.
- **16 GB system RAM** is the revised requirement for both tiers, consistent with a 2x8/2x16 choice (the build's RAM size rests on other notes).
- The 12 GB VRAM hint (3060 12 GB, not the 8 GB 6600 XT) is speculation; video 213 did not report VRAM use. The build's GPUs all have 12 GB or more.
- CPU: the recommended Ryzen 7 5800X / i7-12700K are below a Ryzen 5 7600 in games (general knowledge), so the AM5 pick clears the spec.
