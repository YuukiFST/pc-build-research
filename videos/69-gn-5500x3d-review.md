# 69 · Gamers Nexus: Ryzen 5 5500X3D review

- **Channel:** Gamers Nexus (Steve Burke)
- **Title:** AM4 Lives: AMD Ryzen 5 5500X3D CPU Review & Benchmarks
- **URL:** https://www.youtube.com/watch?v=NdpfV5IkUi0
- **Date:** 2025-08-30 (23 min)
- **Transcript:** `sources/transcripts/20250830_am4-lives-amd-ryzen-5-5500x3d-cpu-review-benchmark_NdpfV5IkUi0/`
- **Captions:** auto-generated (`en-orig`, unedited ASR); several numbers and model names are garbled and flagged below.
- **Sponsor:** Lian Li Lancool 217 case (skipped).

## Context

- The 5500X3D is a Latin America / South America SKU, like the 5600X3D was a Micro Center exclusive in the US.
- A viewer in Brazil (Leo) bought the sample for GN; AMD did not sample it.
- The creator thinks it is down-binned silicon that missed 5700X3D/5600X3D targets (his speculation, not confirmed by AMD).
- Data is new: GN reran its whole suite (built on its Threadripper review data) and appended the 5500X3D.
- No efficiency/power testing in this video: GN is overhauling that suite. No temperatures are given.
- The narration does not name the test GPU, memory or (except Final Fantasy XIV) the resolution.

## Specs

| CPU | Cores | L3 cache | Base | Boost | TDP | Process |
|---|---|---|---|---|---|---|
| Ryzen 5 5500X3D | 6 / 12 | 96 MB | 3 GHz | 4 GHz | 105 W | TSMC 7 nm, AM4 |
| Ryzen 5 5500 (non-X3D) | 6 / 12 | 16 MB | — | — | 65 W | TSMC 7 nm, AM4 |
| Ryzen 5 5600 | 6 / 12 | 32 MB | — | — | 65 W | TSMC 7 nm, AM4 |
| Ryzen 5 5600X3D | 6 / 12 | — | — | "4.4 4 GHz" (captions garble it) | 105 W | — |
| Ryzen 7 5700X3D | 8 / 16 | — | — | 4.1 GHz | 105 W | — |

## Prices

### Brazil (one retailer, the one the viewer used; converted to US$ by GN)

| CPU | Price | Date |
|---|---|---|
| Ryzen 5 5500X3D at launch | US$240-250 | about June-July 2025 ("a couple months ago") |
| Ryzen 5 5500X3D now | captions say "$24" twice (garbled); the conclusion later says "the $200 price that it is now" | August 2025 |
| Ryzen 5 5600X | about the same as the current 5500X3D | August 2025 |
| Core Ultra 5 245K | almost exactly twice the current 5500X3D | August 2025 |
| Ryzen 5 9600X | US$270 | August 2025 |

### US (Newegg / Amazon, August 2025)

| CPU | Price |
|---|---|
| Core Ultra 7 265KF | US$283 (down from US$300) |
| Ryzen 5 9600X | captions say "$25" (garbled) |
| Core i5-14600K | US$190 |
| Ryzen 7 "R seven700" (captions garble the model, likely 7700; not confirmed) | about US$285 |
| Core Ultra 5 "5225" (captions garble the model; not tested yet) | US$212 |
| Ryzen 7 9800X3D | about US$480 |
| Ryzen 7 5800X3D | effectively gone from retail at reasonable prices |
| Ryzen 7 5700X3D | mostly higher prices from third-party sellers; no longer made or sold by AMD as far as GN could tell |

## Clocks

| CPU | All-core (Blender) | Single-core max (Cinebench 1T) |
|---|---|---|
| 5500X3D | 3950 MHz | 3950 MHz (50 MHz short of the 4000 MHz spec; brief blips to 4000 only) |
| 5500 | 4250 MHz | 4250 MHz |
| 5600X3D | 4350 MHz | 4350 MHz |

- First AMD CPU in years GN saw miss its advertised max boost in both workloads.

## Stellaris simulation time (seconds, lower is better)

| CPU | Time | vs 5500X3D |
|---|---|---|
| 9800X3D | 37.1 | best result |
| 5800X3D | 50 | 17% less time |
| 245K | 52 | — |
| 5700X3D | 55 | about 10% less time |
| 5600X3D | 55.6 | about 8% less time |
| 5500X3D | about 61 | baseline (slowest X3D) |
| 12600K | about the same as 5500X3D | — |
| 12700KF | a bit better than 5500X3D | — |

## Gaming benchmarks (average FPS)

| Game | 5500X3D | AM4 X3D peers | Others |
|---|---|---|---|
| Dragon's Dogma 2 | 95 | 5800X3D 108 (+14%); 5600X3D ahead of 5700X3D; 5700X3D close to 5500X3D | 9800X3D 132 (+40%); 12600K and 245K about the same as 5500X3D |
| Baldur's Gate 3 | 102 (1% lows slightly worse than 265K and 12700KF) | 5800X3D +19%; 5600X3D and 5700X3D both about +9% | 9950X3D and 9800X3D top; still CPU-scaling |
| Final Fantasy XIV Dawntrail 1080p | 297 | 5700X3D 302 (+just under 2%); 5600X3D ahead on frequency | 9800X3D about 370; 9950X3D close to 400; 5500X3D beats 14900K and 285K |
| Final Fantasy XIV Dawntrail 1440p | no number spoken | — | more GPU-bound; 9800X3D and 9950X3D about tied with everything down to the 7600 |
| F1 24 | 329 (Intel has better 1% lows) | 5600X3D about +11%, marginally ahead of 5700X3D | 9800X3D 500 (+53%); slightly ahead of Ryzen 5 7600; roughly tied with 245K |
| Cyberpunk 2077 Phantom Liberty | 164 | 5600X3D about +9%; 5700X3D almost +10%; 5800X3D +17% | 9800X3D +37% (near GPU limit with 9950X3D); 5500 123; tied with 245K; 265K about the same; beats 14th gen and non-X3D Ryzen incl. 9700X |
| Starfield | about 119 (unimpressive lows, blamed on the game) | 5600X3D "10 to 11%" lead; 5700X3D passes 5600X3D; 5800X3D 148 (+24%) | ceiling about 200; 5500 88; 5600X 99 |

## Productivity

| Test | 5500X3D | Comparisons |
|---|---|---|
| Blender (one frame, GN logo) | about 30 min | 5500 about the same (slightly faster); 5600X 9% less time; 3700X beats all three; 12600K 18 min (39% less time) |
| 7-Zip compression | 65,000 MIPS | 5600X3D about 70,000; 5500 64,000; 5800X3D 90,000 (+38%); 12600K similar to 5800X3D |
| 7-Zip decompression | 80,000 MIPS | just below 5500; 12600K +18% |
| Chromium compile | 337 min | 5500 355 min; 5600X3D vs 5600X and 5700X3D vs 5700X also favor the X3D |
| Photoshop (Puget) | bottom of the chart (no score spoken) | ahead of 5500; behind 12600K and almost everything else |
| Premiere Pro (Puget, extended) | 6760 | between 5500 and 5600X; 3700X not far off; 12600K and all Ryzen 7000+ significantly better |
| DaVinci Resolve (Puget, experimental chart) | near the bottom (no score spoken) | just behind 3700X and 5600X; ahead of 5500 |

## Power and thermals

- Not tested in this video (efficiency suite under overhaul). No wattage or temperature is spoken.

## Creator's conclusions

- A fine AM4 X3D: it does not fail in any game tested and beats non-X3D parts of its generation, sometimes even a 7600 or 9600X.
- It is nothing like the 5500 non-X3D, whose 16 MB cache was its main flaw.
- Weak for production (compression, rendering, compile); a budget cut-down gaming CPU.
- At US$240-250 (launch) it is too high by US standards; at about US$200 it would be priced like a 9600X in the US.
- In the Brazilian retailer's listing, its current price looks better than the 5600X (same price), 245K (twice the price) and 9600X (US$270).
- Board vendors told GN that end-of-life AM4 boards get routed to South America and parts of Asia, cheaper; that lowers the entry cost for the 5500X3D.
- The 5800X3D remains the top AM4 gaming chip.

## Comparison with video 36 (Ancient Gameplays, 2026-06-13)

- Agree: 5500X3D is a big gain over the 5600X/non-X3D in games (video 36: +14% to +23% vs 5600X; here Starfield 119 vs 99, +20% by arithmetic) and weak in productivity.
- Price differs by date and market: video 36 quotes US$178 / €194 on AliExpress in June 2026; GN quotes US$240-250 at launch and about US$200 in Brazil in August 2025.
- GN puts the 5500X3D level with or slightly above a Ryzen 5 7600 (F1 24, Final Fantasy XIV); video 36 has the 7600X up to 12% faster at 1080p.
  These do not directly contradict (7600 vs 7600X, different games and memory), but GN's view is the more favorable to the 5500X3D.
- Power: video 36 measured 83 W max in games; GN measured none.

## Relevance to the build

- Dropping from 5700X3D to 5500X3D costs 2% (Final Fantasy XIV) to 10% (Cyberpunk, Stellaris) here; 5800X3D leads by 14-24%.
  For an AM4 alternative, the 5700X3D/5600X3D stays the better pick if priced close (inference from these gaps).
- 9800X3D is 37-53% ahead in CPU-bound tests, so AM5 keeps the upgrade headroom the AM4 path lacks.
- It is a Brazil-market SKU, so availability here is real; the August 2025 price (about US$200 converted) must be checked against current Brazilian listings and the 7500F/7600 + AM5 board + DDR5 total.
- The 105 W TDP and the creator's lower-quality-silicon theory suggest it may need more voltage for its clocks (his speculation); with no temperature data, cooling margin at 40°C ambient is unverified (inference).
- Single-core clock tops at 3950 MHz, below spec; a known limit, not a defect worth avoiding by itself.
