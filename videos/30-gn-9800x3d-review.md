# 30 · Gamers Nexus: Ryzen 7 9800X3D review

- **Channel:** Gamers Nexus (Steve Burke)
- **Title:** RIP Intel: AMD Ryzen 7 9800X3D CPU Review & Benchmarks vs. 7800X3D, 285K, 14900K, & More
- **URL:** https://www.youtube.com/watch?v=s-lFgbzU3LY
- **Date:** 2024-11-06 (38 min, launch-day review)
- **Transcript:** `sources/transcripts/20241106_rip-intel-amd-ryzen-7-9800x3d-cpu-review-benchmark_s-lFgbzU3LY/`

## Context

- Zen 5 X3D: the extra cache die moved under the core complex, so the cores sit closer to the heat spreader.
  AMD spends the freed thermal headroom on a higher power limit and clocks.
- The narration does not name the test GPU or the resolution of the gaming charts.
  The creator says Rainbow Six Siege and Total War: Warhammer III hit a GPU limit, and that a future Nvidia flagship would be needed to find the CPU ceiling.
- Prices are US$, US market, collected in the days before 2024-11-06.
- Captions are auto-generated (`en-orig`). CPU names come out garbled ("9800 x2d", "1400k", "750x"); garbled numbers are flagged in the tables.

## Prices (US$, early November 2024)

| CPU | Price | Note |
|---|---|---|
| Ryzen 7 9800X3D | $480 | MSRP, not yet listed |
| Ryzen 7 7800X3D | $476 | Out of stock; former Newegg price $450 |
| Ryzen 7 7800X3D (history) | $300-330; about $360 in August | Price stabilized higher before the launch |
| Ryzen 7 5700X3D | $187-230 | |
| "750x" (16-core part) | about $500 | Captions garble the name; creator calls it the pick for non-gaming work on AM5 |
| Core Ultra 9 285K | $630 | "You shouldn't buy it" |
| Core Ultra 7 265K | $400 | |
| Core i9-14900K | $440 | |
| Core i7-14700K | $347 | |
| Core Ultra 5 245K | $320 | Mentioned in the Blender segment |

## Clocks and voltage

| Test | 9800X3D | 7800X3D |
|---|---|---|
| Blender all-core average | 5225 MHz, flat | 4800-4890 MHz, variable |
| Cinebench single-thread max | 5225 MHz | "50/50 MHz" (captions garble the number) |
| Blender VID (software) | 1.18 V | about 1.07 V |
| Baldur's Gate 3 all-core (HWiNFO) | about 5225 MHz | bounces between 4500 and 5050 MHz |

## Temperatures (Blender all-core, 21°C ambient, Arctic Liquid Freezer II 360 at 100% pump and fans)

| Sensor / CPU | °C |
|---|---|
| 9800X3D Tdie | about 77 |
| 9800X3D CPU die average | similar to Tdie |
| 9800X3D L3 cache | just over 50 |
| 9800X3D IO die | about 41 |
| 9800X3D hotspot | about 50 |
| 9700X Tdie (stock, lower power) | about 52 |
| 9700X Tdie with PBO max (13 W more than the stock 9800X3D) | about 86 |

- The creator warns that Zen 5 sensors moved to cooler spots, so these readings do not compare directly with the 7800X3D's.

## Gaming benchmarks (average FPS)

| Game | 9800X3D | 7800X3D | 5800X3D | 14900K | 285K | Notes |
|---|---|---|---|---|---|---|
| Dragon's Dogma 2 | 129 | 111 (+16.2% for 9800X3D) | — | Captions garble it: "about 177% up from 10 19.6 FPS" | — | "5800X3D over the 285K we saw 23% uplift" (the captions do not make clear which CPU leads by 23%). Lows proportional to averages. |
| Final Fantasy XIV Dawntrail | 373 | +5.6% for 9800X3D | +11.8% for 9800X3D; 334 | 310 ("1400k" in captions; video 43 gives 310 for the 14900K) (+20.2%) | 270 (+38.3%) | Ryzen 7 2700 / 2600 about 145-150; Ryzen 5 3600 170; Intel "1200f" (name garbled) 186 |
| Baldur's Gate 3 | 160 | 124-126 (+26.9%) | 120 (+33.3%) | 105 (+53.2%) | 100 (+60%) | Outlier, rechecked with two other reviewers. 7800X3D already about 21% ahead of 14900K. Tighter frame times on 9800X3D. |
| Rainbow Six Siege | 643 | 622 (+3.4%) | +12% for 9800X3D (captions say "5800 X", unclear if X or X3D) | 586 (+10%) | about +10% for 9800X3D | GPU-bound; APO changes 14900K by about 10 FPS, 285K within error |
| Starfield | 169 | 145 (+16%) | 128 (+31.4%) | 135 (+24.6%) | 143 (+18%); 152 with DDR5-8600 | Ryzen 5 2600 59; Ryzen 7 2700 66; Ryzen 5 3600 70; i3-12100F 71 |
| F1 24 | 464 | 438 (+5.8%) | 391 (+18.6%) | 385 (+21%) | 344 (+35%) | |
| Total War: Warhammer III | 490 | within error | 457 (+7%) | +5% for 9800X3D ("1400k" in captions) | +8% for 9800X3D | GPU-bound; i9 parts have 0.1% low problems |

- Cyberpunk 2077 Phantom Liberty appears only in the value and power charts; the narration gives no FPS for it.

## Stellaris simulation time (seconds, lower is better)

| CPU | Time |
|---|---|
| 9800X3D | 25.8 |
| 9700X | 30.3 |
| 285K DDR5-8600 | 31.1 |
| 285K stock | 32.5 |
| 5800X3D | 35.4 |
| 5800X | 40.7 |

| Comparison | Time reduction |
|---|---|
| 9800X3D vs 7800X3D | 17.6% |
| 9800X3D vs 285K stock | 21% |

## Power and efficiency

| Test | 9800X3D | 7800X3D | Others |
|---|---|---|---|
| 7-Zip compression, MIPS/W | 1298 (98.4 W) | more efficient than 9800X3D (no number) | 9700X 1389 (81.6 W); 285K 1051; 14900K 672; 5700X3D just under the 9800X3D |
| 7-Zip decompression, MIPS/W | 1482 | more efficient (no number) | 5600X 60 W, just above; "750x" 183 W; same part in eco mode 133 W and 1936 MIPS/W; "750 x2d" 124 W; 285K 162 W and 1194 MIPS/W |
| Baldur's Gate 3, FPS/W | 2.4 | 2.3 (about 13 W lower) | 245K 1.3; 285K 1.1 |
| Starfield, W | 98.7 | 69 | 7800X3D wins efficiency; 285K 1 FPS/W; 14900K about 0.7 FPS/W (the transcript splits this number across a paragraph break) |
| Stellaris, W and sims/Wh | 54 W; 2.6 | 2.7 (about 4% better, 12 W lower) | 245K 1.9; 285K 1.5 |
| Final Fantasy XIV, W and FPS/W | just under 54 W; 7 | about 43 W | 5700X3D 39 W, above the 9800X3D in FPS/W |

- Experimental chart: in Starfield and Phantom Liberty the performance gain costs a larger percentage of extra power; Baldur's Gate 3 and Stellaris scale about linearly.

## Productivity

| Test | 9800X3D | Comparisons |
|---|---|---|
| Blender (GN intro frame) | 12.5 min | Tied with 245K; 16% less time than 9700X; 7800X3D 15.9 min |
| 7-Zip compression | 128,000 MIPS | Within error of 14600K and 13600K; "133% jump" over 9700X (captions likely garble the percentage); 285K about 170,000 (DDR5-6000), nearly 202,000 (DDR5-8600) |
| 7-Zip decompression | 146,000 MIPS | Between 12900K and 7700X; +10.2% over 7800X3D |
| Chromium compile | 130 min | 7800X3D 160 min (18% reduction); 9700X 149 min; tied with 14600K and 245K |
| Premiere Pro (Puget) | "10,50 points" (captions cut the number) | 9700X and 7800X3D about 9100; 265K +6.6% over 9800X3D |
| Photoshop (Puget) | ahead of the 16-core part and 9700X | 7800X3D 10,162; 9800X3D lead 1% |

## Value simulation (9800X3D fixed at $480)

| 7800X3D price | Creator's reading |
|---|---|
| Near parity (about $476-480) | 9800X3D has clear value advantages in Dragon's Dogma 2, Baldur's Gate 3, Starfield, Phantom Liberty; same value in F1, Rainbow Six, Final Fantasy |
| $420 | Starfield value gain mostly gone |
| $400 | 7800X3D becomes the better value broadly |

## Creator's conclusions

- The 9800X3D is the new gaming king and, at a price near the 7800X3D's, a worthwhile upgrade.
- Gap over the 285K: 40-60% depending on the game, 40-52.3% without Baldur's Gate 3, 25-35% in GPU-unbound titles excluding the heaviest ones.
- AMD traded some efficiency for a lot of gaming performance; it is still efficient overall.
- For production-first systems, buy a different CPU.
- If the 7800X3D falls to $400-420, consider it.

## Relevance to the build

- Supports the 7800X3D vs 9800X3D gap: +3.4% to +26.9% per game, around 16% in the CPU-heavy titles (Dragon's Dogma 2, Starfield), small where the GPU limits.
  At 1080p/1440p with a mid-range GPU the gap shrinks further (see video 03).
- Power: the 9800X3D draws 54-99 W in games against 43-69 W for the 7800X3D.
- Heat: 77°C Tdie at 21°C ambient on a 360 mm AIO at full speed.
  Inference: at 40°C ambient the same load would add roughly the ambient difference, so a strong cooler matters (see videos 07 and 09).
- The pricing logic still applies: the 9800X3D is worth it only near 7800X3D price parity; prices here are November 2024 US$ and must be rechecked for Brazil.
