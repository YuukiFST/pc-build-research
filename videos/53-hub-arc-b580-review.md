# 53 · Hardware Unboxed: Intel Arc B580 review vs RTX 4060 and RX 7600

- **Channel:** Hardware Unboxed (Steve Walton)
- **Title:** Intel Arc B580 Review, The Best Value GPU! 1080P & 1440p Gaming Benchmarks
- **URL:** https://www.youtube.com/watch?v=aV_xL88vcAQ
- **Date:** 2024-12-12
- **Duration:** 26 min
- **Transcript:** `sources/transcripts/20241212_intel-arc-b580-review-the-best-value-gpu-1080p-144_aV_xL88vcAQ/` (auto-captions, `en-orig`)

## Context and caption notes

- Launch-day review at the US$250 MSRP. Card tested: Intel Arc B580 Limited Edition (dual fan, compact PCB, second fan blows through). AIB models were on hand but under a later embargo (24 hours).
- The auto-captions mangle model names: "RTX 4060" often appears as "460", "RTX 3060 Ti" as "360 TI" / "36 TI", "1440p" as "144p" or "4 40p". Context fixes these; other doubtful names are flagged per row.
- Some percentages read "177%" where the context implies a small gap (Dying Light 2 at 1080p, Dragon Age resolution drop). They are recorded as "illegible" below, not corrected.
- The ray tracing section is cut in the captions: the first RT game (Metro Exodus Enhanced) and the start of Alan Wake 2 are missing; only "53% faster than the 7600" survives for Alan Wake 2.
- Many per-GPU values sit only on screen charts; the note records only what the narration says.

## Test setup

| Item | Value |
|---|---|
| CPU | Ryzen 7 9800X3D (updated GPU test system, all data new, collected over the past week) |
| Raster settings | Maximum in-game quality, no upscaling, unless noted (Cyberpunk: high preset, upscaling off, tested in game, not the built-in benchmark; Hogwarts: high preset; The Last of Us Part I at 1440p: ultra) |
| RT settings | Quality upscaling at 1080p and 1440p: DLSS for supporting GeForce, FSR for Radeon and non-DLSS GeForce, XeSS for Arc |
| Thermal test | Enclosed ATX case, room temperature 21°C |
| Drivers | Initial review driver had stability issues in Star Wars Outlaws and Black Myth: Wukong; Intel fixed both with a new driver before reviews went live |

## Specs and prices (US$, December 2024)

| Item | Arc B580 |
|---|---|
| Architecture | Xe2 (Battlemage): 2nd-gen Xe core with SIMD16, RT unit with 2x throughput, 2nd-gen XMX |
| Process / die | TSMC 5 nm (captions: "5 n"), 19.6 billion transistors, 272 mm² |
| Units | 20 Xe cores, 160 Xe vector engines, 160 XMX engines, 20 RT units, 160 TMUs, 80 ROPs |
| Clocks | 2,670 MHz base, 2,850 MHz boost |
| Memory | 12 GB GDDR6, 19 Gbps, 192-bit, 456 GB/s |
| Board power | 190 W |
| Interface | PCIe 4.0 x8 |
| MSRP | 250 |

| Other price quoted | US$ |
|---|---|
| RTX 4060 current asking price | 300 |
| Arc B570 (10 GB, next month) | 220 (B580 is a 30 premium) |
| RT "not enjoyable" below | 600 (current-gen Nvidia) |

## Raster results (narrated)

| Game | Res | B580 FPS | vs RTX 4060 | vs RX 7600 | Other comparisons |
|---|---|---|---|---|---|
| Star Wars Jedi: Survivor | 1080p | not narrated | +7% | +10% | 5% slower than 6700 XT, 7% slower than RTX 3060 Ti |
| Star Wars Jedi: Survivor | 1440p | 51 | +16% | +19% | matches 6700 XT |
| A Plague Tale: Requiem | 1080p | 77 | +20% | +18% | "not much slower" than 4060 Ti |
| A Plague Tale: Requiem | 1440p | 56 | +24% | +21% | |
| Cyberpunk 2077 Phantom Liberty (high) | 1080p | 90 | +15% | +11% | on par with 6700 XT and 3060 Ti |
| Cyberpunk 2077 Phantom Liberty (high) | 1440p | 63 | +29% | +19% | very close to 4060 Ti |
| Dying Light 2 | 1080p | 74 | illegible ("177%") | +21% | 4060 Ti-like |
| Dying Light 2 | 1440p | not narrated | +25% | +34% | 1 frame ahead of 4060 Ti |
| Dragon Age: The Veilguard | 1080p | 52 | -15% | not narrated | matches 6700 XT |
| Dragon Age: The Veilguard | 1440p | not narrated | slightly ahead | not narrated | B580 lost illegible % ("177%") going to 1440p; 4060 lost 37%; RX 7600 runs out of VRAM; 8 GB 4060 Ti up to 11% slower than 16 GB model |
| War Thunder | 1080p | not narrated | +7% | +5% | matches 7700 XT and 3060 Ti |
| War Thunder | 1440p | not narrated | +16% | +11% | |
| Spider-Man Remastered | 1080p | 152 | almost +70% | almost +50% | comparable to 4060 Ti |
| Spider-Man Remastered | 1440p | not narrated | +43% | +47% | margins shrank at 1440p |
| Hogwarts Legacy (high) | 1080p | 71 | matches | -7% | |
| Hogwarts Legacy (high) | 1440p | not narrated | +11% | matches | |
| Space Marine 2 | 1080p | 62 | -16% | -18% | |
| Space Marine 2 | 1440p | not narrated | slightly ahead | not narrated | small drop vs resolution |
| The Last of Us Part I | 1080p | 75 | +10% | +14% | |
| The Last of Us Part I (ultra) | 1440p | 54 | +29% avg, +110% 1% low | not narrated | 8 GB cards stutter, 1% lows crushed |
| Star Wars Outlaws | 1080p | 40 | +18% | +18% | 1440p "out of the question" |
| Starfield | 1080p | not narrated | -20% | not narrated | poor frame times, same issue as A770 |
| Starfield | 1440p | 30 | not narrated | not narrated | |

## Averages and value

| Metric | Result |
|---|---|
| 12-game avg 1080p | +7% vs RTX 4060, +8% vs RX 7600 |
| 12-game avg 1440p | +14% vs RTX 4060, +21% vs RX 7600; alongside RTX 3060 Ti, just ahead of 6700 XT |
| RX 6600, 12-game avg 1440p | 34 FPS; B580 almost 70% faster for about 30% more money, 50% more VRAM |
| Cost per frame 1440p, MSRP | 24% cheaper than RX 7600, 27% cheaper than RTX 4060 |
| Cost per frame 1440p, launch retail | 21% cheaper than RX 7600, 27% cheaper than RTX 4060 |
| HUB success threshold (set in advance) | 20% discount per frame vs RTX 4060 |
| Fair prices proposed | RX 6600 at most 130; RX 7600 200 (180 "more attractive", cut of at least 30%); RTX 4060 200 at most (from 300) |

## Power

| Game | B580 vs RTX 4060 power | Delta | B580 perf vs 4060 |
|---|---|---|---|
| Star Wars Outlaws | +22% | +49 W | +8% |
| Starfield | +16% (about same as RX 7600) | not narrated | 4060 23% faster |
| Space Marine 2 | +27% | +56 W | +6% |
| Summary | about 50 W more than RTX 4060 | | "not a deal breaker" |

## Thermals and clocks (Limited Edition, 21°C room, enclosed ATX case)

| Metric | Value |
|---|---|
| GPU peak | 62°C |
| Memory peak | 70°C |
| Core clock under load | 2,850 MHz |
| Fan speed | 1,250 to 1,350 RPM |
| Noise | No dB figure; "very cool and quiet" |

## Ray tracing results (quality upscaling)

| Game / setting | Res | B580 FPS | vs RTX 4060 | vs RX 7600 | Notes |
|---|---|---|---|---|---|
| Metro Exodus Enhanced | both | captions cut | captions cut | captions cut | |
| Alan Wake 2 | 1080p | captions cut | "respectable" | +53% | 4060 averages 30 FPS with DLSS Quality; 1440p out of question; "RTX 470" (likely 4070, captions unclear) questionable |
| Cyberpunk 2077 (RT ultra) | 1080p | 58 | +14% | not narrated | |
| Cyberpunk 2077 (RT ultra) | 1440p | 41 | nearly +60% | not narrated | "a real struggle" |
| Spider-Man Remastered (max RT) | 1080p | 67 | -20% | not narrated | slowest GPU tested; odd scaling confirmed by Intel, no explanation |
| Spider-Man Remastered (max RT) | 1440p | not narrated | -12% | not narrated | almost no change vs 1080p |
| Black Myth: Wukong (very high RT) | 1080p | not narrated | 4060 +84% | not narrated | no sub-US$400 GPU playable |
| Dying Light 2 (high RT) | 1080p | 62 | +11% | +41% | |
| Dying Light 2 (high RT) | 1440p | 45 | +18% | +67% | |
| 6-game RT avg | 1080p | | -20% | +55% | 4060 itself unusable in Alan Wake 2 and Wukong |
| 6-game RT avg | 1440p | | -18% | not narrated | 4060 well below 60 FPS in AW2, CP2077, DL2, Wukong |

## Creator's conclusions

- The B580 is the new go-to entry-level GPU; "impossible to recommend anything else" under US$300.
- At least 20% better value per frame than RX 7600 and RTX 4060, before counting 12 GB vs 8 GB VRAM, which HUB calls "invaluable" going forward.
- Stability good, not flawless; more likely to hit issues than with RX 7600 or RTX 4060, which justifies the 20% discount. Most issues were fixed before launch.
- About 50 W more than the RTX 4060 is not a deal breaker.
- RT should not be a priority for any GPU under US$600; the 4060 is faster in heavy RT but still unplayable there.
- The RX 7600 and RTX 4060 are 1.5 years old and due for replacement within about 6 months.
- B570 (US$220, 10 GB) likely not worth waiting for; the B580 is worth the US$30 premium.
- Main concern: availability. Retailers reported pre-sales sold out, so stock likely limited for a few months.
- Intel should fully commit to discrete Arc GPUs.

## Relevance to the build

- 1080p/1440p raster: +7%/+14% over RTX 4060 and +8%/+21% over RX 7600, with 12 GB VRAM. The 1440p lead and the TLOU 1% lows (+110%) favour the user's 1440p ceiling.
- Weak titles exist: Space Marine 2 (-16%), Dragon Age at 1080p (-15%), Starfield (-20%, bad frame times). Check the user's own games.
- CPU overhead: tested only with a Ryzen 7 9800X3D, so this video says nothing about Arc driver overhead on budget CPUs. Pair-CPU scaling needs another source (open item).
- Thermals: 62°C GPU / 70°C memory at 21°C room. At 40°C ambient, add roughly 19°C (general knowledge, linear-offset assumption): about 81°C GPU / 89°C memory, still workable but with less margin.
- Power: about 50 W more than the RTX 4060 (190 W board power). Adds heat in a 40°C room; PSU impact is small.
- Prices are US$ MSRP at December 2024 launch; Brazilian street price and availability must be checked separately. Prices quoted are now about two years old.
- Data predates RTX 50 / RX 9000 entry cards; the creator expected 4060/7600 replacements within 6 months.
