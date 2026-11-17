# 38 · Hardware Unboxed: Intel Core Ultra 7 265K review

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Intel Core Ultra 7 265K Review, vs. 7800X3D, 5800X3D, 14700K + More
- **URL:** https://www.youtube.com/watch?v=9RcYrliKgvg
- **Date:** 2024-10-25
- **Transcript:** `sources/transcripts/20241025_intel-core-ultra-7-265k-review-vs-7800x3d-5800x3d_9RcYrliKgvg/`

## Specifications

| Spec | Core Ultra 7 265K | Note |
|---|---|---|
| Cores / threads | 8P + 12E, 20 threads | No Hyper-Threading on Arrow Lake. |
| P-core clock | 3.9 GHz base, 5.5 GHz boost | Boost 2% lower than the 14700K. |
| E-core clock | 3.3 GHz base, 4.6 GHz boost | 7% higher than the 14700K's E-cores. |
| L3 cache | 30 MB | |
| L2 cache | 36 MB total | 3 MB per P-core, 4 MB per 4-core E cluster. |
| Base TDP / max turbo | 125 W / 250 W | |
| Memory | DDR5-5600 UDIMM, DDR5-6400 CUDIMM | Dual channel. |
| PCIe | 20 × PCIe 5.0 + 4 × PCIe 4.0 | DMI 4.0 x8 to the chipset. |
| Price | US$395 per 1,000 units | Expected retail around US$400. |

## Test setup

- Platform and test systems as in HUB's 285K review; the spec slide is not in the transcript.
- Cooler: MSI MAG Coreliquid I360 with a bracket that moves the cold plate north, worth 3°C on Arrow Lake per MSI.
- Most comparisons use DDR5-7200 on the Intel parts.
- Cyberpunk 2077: "prioritize P-cores" hybrid setting enabled (about +15%). Homeworld 3: High Performance power plan instead of Balanced.
- The transcript does not state the gaming resolution.

## Load behavior and productivity

| Test | 265K | Comparisons |
|---|---|---|
| Cinebench load clocks | E-cores 4.6 GHz, P-cores 5.2 GHz avg | Within the 250 W limit. |
| Cinebench peak temperature | 84°C | TjMax 105°C. |
| Cinebench multi-core | Just under 2,200 points | +8% vs 14700K, +18% vs 9900X; about 14900K level and a part captioned "795x". |
| Cinebench single-core | 145 points | +4% vs 9900X, +14% vs 14700K. |
| Cinebench power | 218 W | About 12900K and 14600K level, plus two parts the captions write as "750x" and "950x". Almost 100 W (29%) less than the 14700K. 7950X3D: similar score with 33% less power. |
| 7-Zip compression | | -6% vs 14700K (same DDR5-7200); ≈9900X. |
| 7-Zip decompression | | -15% vs 14700K, -18% vs 9900X (no SMT). |
| Blender Open Data | | +7% vs 14700K, +8% vs 9900X; about 14900K. |
| Corona 10 | | +10% vs 14700K; about 14900K and 9900X. |
| Photoshop 2025 | Only matches the 12600K | HUB is still investigating. |
| Premiere Pro | Slower than 14700K and 9900X | |

## Gaming

Only Cyberpunk gives an FPS figure in the transcript; the rest are relative.

| Game | 265K result |
|---|---|
| Star Wars Jedi: Survivor | Behind all competitors: -10% vs 14700K, -9% vs 9700X, -6% vs 9900X, almost -30% vs 7800X3D. |
| The Last of Us Part I | Slightly beats the 14900K; +12% vs 9900X. |
| Cyberpunk 2077 Phantom Liberty | 148 FPS avg (DDR5-7200, P-cores prioritized); still -10% vs 14700K. Disabling E-cores did not help. |
| Hogwarts Legacy | About 9600X and 14600K; behind 9700X; 7800X3D far ahead. |
| Assetto Corsa Competizione | Below 12900K, just above 12700K. -8% vs 14700K, -15% vs 9900X, -22% vs 9700X, -39% vs 7800X3D. |
| Remnant 2 | About 14700K; slightly above 9900X. -7% vs 9700X, -15% vs 7800X3D. |
| Homeworld 3 | -3% vs 14700K, -8% vs 9900X (with the High Performance plan). |
| A Plague Tale: Requiem | Trails a part captioned "1400k" by 18%. Unsolved; Intel investigating. |
| Counter-Strike 2 | Below the 14600K; the gap to the 14700K is captioned "133%" (garbled). Unsolved. |
| Starfield | Below the 14700K; beats the Zen 5 parts. |
| Space Marine 2 | -5% vs 14700K; slower than every AMD part tested. |
| Hitman 3 | -5% vs 14700K; good vs 9700X and 9900X. |
| Watch Dogs: Legion | ≈9900X; much slower than 9700X; -14% vs 14700K. |
| Star Wars Outlaws | -6% vs 14700K; faster than 9700X and 9900X. |

## Gaming power

| Game | Result |
|---|---|
| Cyberpunk 2077 | 265K comparable to a part captioned "19900 X" (garbled); HUB says this game is a poor efficiency example because the 265K performs badly in its test section. |
| The Last of Us Part I | 5% less power than the 9900X for 12% more FPS. 45% more power than a part captioned "750x 3D" with slightly less FPS. |

## 14-game average

| Comparison | 265K |
|---|---|
| vs 14700K | -8% |
| vs 9900X | -4% |
| vs 285K | 5% slower, almost 40% cheaper |

## Cost per frame (US$, retail around 2024-10-25)

| CPU | Price | Value vs 265K |
|---|---|---|
| Core Ultra 7 265K | About 400 (expected) | Baseline; far better than the 285K, slightly better than the 9900X. |
| Ryzen 7 7800X3D | 480 ("inflated"; was 340 a few months earlier) | 4% better. |
| Ryzen 7 7700X | 275 | 35% better. |
| Core i7 14700K | Not read out | Nearly 20% better. |
| Core i5 14600K | Not read out | 35% better, and faster overall. |
| Ryzen 9 7950X3D | 480 | HUB's pick for gaming plus productivity. |

## Creator's conclusions

- "The 265K sucks" for gaming value; "essentially dead on arrival" at about US$400.
- Even if Intel fixes gaming to 14700K parity, that is 7700X-like gaming for a 45% price premium.
- Heavy CPU-load games make Arrow Lake "fall in a heap"; lighter loads hide it.
- Power is the biggest improvement; productivity is good, but the 7950X3D is a better balance and Zen 5 X3D is coming.

## Relevance to the build

- Does not change the AM5 pick. HUB's own value chart puts the 7700X (US$275) 35% ahead of the 265K, and the 265K needs a Z890 board.
- Agrees with video 37 (GN): weak gaming, better productivity, no recommendation.
- Data is from launch (October 2024); BIOS and Windows fixes may have changed results since.
