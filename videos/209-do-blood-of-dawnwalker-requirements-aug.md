# 209 · Daniel Owen: The Blood of Dawnwalker revised requirements (August 2026)

- **Channel:** Daniel Owen
- **Title:** They "lowered" it- The Blood of Dawnwalker PC System Requirements Analysis
- **URL:** https://www.youtube.com/watch?v=71LQ72AcAOc
- **Date:** 2026-08-19 (21 min)
- **Transcript:** `sources/transcripts/20260819_they-lowered-it-the-blood-of-dawnwalker-pc-system_71LQ72AcAOc/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; the chart is on screen and only partly read aloud.
- **Sponsor:** none spoken.
- No benchmark: the second, revised requirements chart, released shortly before the 2 September 2026 launch. Unreal Engine 5 RPG by former Witcher 3 developers. The earlier, higher chart is covered in video 238.
- The new chart assumes upscaling on every tier; the developer replied on X that it means **Balanced** (DLSS/FSR/XeSS).

## Revised requirements (all with Balanced upscaling)

| Tier | Target | CPU | GPU | VRAM | RAM |
|---|---|---|---|---|---|
| Minimum | 1080p 30, low | Core i5-11400F / Ryzen 7 2700X | GTX 1060 / RX 580 | 6 GB | 16 GB |
| Medium | 1080p 60, medium | Core i7-11700K / Ryzen 7 5700X | RTX 2060 Super, GTX 1070 Ti, RX 5700, Arc A750 | 8 GB | 16 GB |
| Recommended | 1440p 60, high | Core i7-11700K / Ryzen 7 5700X (unchanged) | RTX 4060, RX 7600 XT, Arc B580 | 8 GB | 16 GB |
| Ultra | 4K 60, ultra | Core i7-12700K / Ryzen 7 7800X3D | RTX 4070 Ti / RX 9070 (captioned "RX 970") | 12 GB | 16 GB |

## Changes from the earlier chart (as spoken; see video 238)

| Item | Earlier chart | Revised chart |
|---|---|---|
| Upscaling | none (native) | Balanced |
| Minimum GPU | GTX 1070, RTX 3050, RX Vega 56, Arc A580 | GTX 1060, RX 580 |
| Minimum CPU | Core i7-8700K / Ryzen 7 3700X | Core i5-11400F / Ryzen 7 2700X |
| 60 FPS CPU | Ryzen 9 7900X / Core i5-13600 (for 60 FPS high) | Ryzen 7 5700X / Core i7-11700K |
| 1080p 60 | high, native, 12 GB VRAM | medium, Balanced, 8 GB VRAM |
| 4K 60 ultra GPU | RTX 5090 | RTX 4070 Ti / RX 9070 |
| Oddity | "RTX 5060 with at least 12 GB" (no such card) | none spoken |

## Relative performance used (TechPowerUp chart, on screen)

| Comparison | Spoken figure |
|---|---|
| RX 5500 XT vs GTX 1060 | within 3% |
| GTX 1660 vs GTX 1060 | +17% |
| RTX 3050 vs GTX 1060 | about +20% |
| RTX 2060 Super vs GTX 1060 | about +67% |
| GTX 1070 Ti vs RTX 2060 Super | 89% |
| RX 5700 vs RTX 2060 Super | 92% |
| Arc A750 vs RTX 2060 Super | about +12% |
| RTX 4060 vs RTX 2060 Super | about +36% |
| Arc B580, RX 7600 XT vs RTX 4060 | about equal (10-15% game-to-game swing) |
| RTX 4070 Ti vs RTX 4060 | +85% |
| RX 9070 vs RTX 4060 | about double |
| RX 9070 vs RTX 4070 Ti | faster, within about 10% |

## Prices and dates spoken

| Part | Launch | Price |
|---|---|---|
| GTX 1060 | July 2016 | $300 |
| RTX 2060 Super | 2019 | $400 (8 GB) |
| RTX 4060 | June 2023 | $300 (8 GB) |
| RTX 4070 Ti | January 2023 | $800 (12 GB) |
| RX 9070 | current gen | about $600 (August 2026, US) |
| Ryzen 7 5700X | 2022 | $299 (8 cores / 16 threads) |
| Ryzen 9 7900X | 2022 | $550 (12 cores / 24 threads) |

## Creator's conclusions

- Most of the GPU drop comes from adding Balanced upscaling, maybe plus real optimization. The CPU drop cannot come from upscaling, so either the old chart overstated it or the CPU side was optimized.
- Balanced at 1080p is more aggressive than he likes (about 630p internal); fine at 1440p with FSR 4 / DLSS 4; at 4K he would use Performance.
- A +67% step from minimum to medium cannot double FPS, so the 30 FPS tier may average nearer 40.
- The 2700X / 11400F likely miss 60 FPS in dense NPC areas; his Ryzen 5 5600X usually averages ~60 in the heaviest UE5 areas, dipping below, and a 5700X adds headroom.
- Keeping the same CPU from 1080p medium to 1440p high is correct; the 7800X3D jump at ultra may reflect hardware Lumen.
- 16 GB RAM on every tier is welcome given RAM prices. He plans to benchmark it at launch if time allows.

## Relevance to the build

- **RX 9060 XT 16GB:** well above the 1440p 60 high tier (RTX 4060 / RX 7600 XT class; general knowledge), so 1440p high Balanced at 60+ is expected, and 1080p high native is plausible (inference).
- **RX 9070 GRE / 9070 / 9070 XT:** the RX 9070 is the listed 4K 60 ultra card (with Balanced upscaling), so 1440p ultra is within reach for this tier (inference).
- **CPU:** the 60 FPS tiers ask for a Ryzen 7 5700X; a Ryzen 5 7600 is faster in games (general knowledge). A Ryzen 5 5600 sits a bit under it; Owen's 5600X experience says ~60 with dips in UE5. Ultra asks for a 7800X3D, possibly because of hardware RT.
- Requirements only; a launch benchmark is still needed.
