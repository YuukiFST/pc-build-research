# 72 · Hardware Unboxed: 6 vs 8 cores in Battlefield 6 (Zen 5, Zen 3, Zen+)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Why Gamers DON'T Need More Cores, 6-Cores Still Works Well!
- **URL:** https://www.youtube.com/watch?v=AR9V8RTvVcM
- **Date:** 2025-08-27 (18 min)
- **Transcript:** `sources/transcripts/20250827_why-gamers-dont-need-more-cores-6-cores-still-work_AR9V8RTvVcM/`
- **Captions:** auto-generated (`en-orig`, unedited)

## Test setup

- One game only: Battlefield 6 (open beta), Conquest multiplayer, described as one of the most CPU-demanding scenarios possible.
- Each pair of CPUs was benchmarked simultaneously: both systems recorded in the same match at the same time, doing much the same thing; each pass ran just over 2 minutes.
- GPU: GeForce RTX 5090 in both systems.
- Resolutions: 1080p (main CPU test) plus 1440p; presets low and ultra.
- Real 6-core and 8-core retail parts were compared; no cores were disabled in this test.
  (Disabling cores appears only in the creator's recap of his older 8700K vs 2700X tests, see below.)

| Pair | Cores | Clock lock | Memory |
|---|---|---|---|
| Zen 5: Ryzen 5 9600X vs Ryzen 7 9700X | 6 vs 8 | both 5.4 GHz | DDR5-6000 CL30 |
| Zen 3: Ryzen 5 5600X vs Ryzen 7 5800X | 6 vs 8 | both 4.7 GHz | DDR4-3600 CL14 |
| Zen+: Ryzen 5 2600X vs Ryzen 7 2700X | 6 vs 8 | not stated | not stated |

## Results: 8-core advantage over the 6-core part (Battlefield 6)

| Pair | Resolution / preset | Avg FPS | 1% low | Notes |
|---|---|---|---|---|
| 9700X vs 9600X | 1080p low | 168 vs 161 FPS, +4% | +2.5% | CPU utilization 60-65% (9700X) vs 80-85% (9600X); both excellent frame times |
| 9700X vs 9600X | 1440p low | +4% | not stated | Still heavily CPU-bound, frame rates much the same as 1080p |
| 9700X vs 9600X | 1080p ultra | +9% | +10% | Ultra loads the CPU more, so the gap grows |
| 9700X vs 9600X | 1440p ultra | +9% | not stated | |
| 5800X vs 5600X | 1080p low | +5% | very similar | Frame times very similar |
| 5800X vs 5600X | 1440p low | +8% | almost no difference | Both excellent frame times |
| 5800X vs 5600X | 1080p ultra | +6% | +4% | |
| 5800X vs 5600X | 1440p ultra | both around 90 FPS | both 65-70 FPS | "Very similar performance" |
| 2700X vs 2600X | 1080p low | +20% | +25% | 2700X 1% low above 60 FPS; 2600X just below 50 FPS |
| 2700X vs 2600X | 1440p low | +14% | +10% | 2600X keeps 1% lows above 60 FPS |
| 2700X vs 2600X | 1080p ultra | +15% | +16% | |
| 2700X vs 2600X | 1440p ultra | +20% | +16% | |

Absolute FPS were spoken only for the 9600X/9700X at 1080p low and the Zen 3 pair at 1440p ultra; the other results are given as percentages only.

## Cross-generation and summary numbers

| Claim | Number |
|---|---|
| 8-core vs 6-core core count (each pair) | +33% cores |
| 9700X vs 9600X, overall | up to 10% faster |
| 9700X vs 9600X price | about 50% more (no currency or date stated) |
| Ryzen 5 7600X (6-core Zen 4) vs Ryzen 7 5800X (8-core Zen 3), same test conditions | 7600X almost 40% faster (stated right after the Zen 3 1440p low result; the exact preset is not otherwise named) |
| 2700X vs 2600X, overall | about 10-20% faster depending on load |

## Prices cited

| CPU | Price | When |
|---|---|---|
| Ryzen 7 2700X vs Ryzen 5 2600X | 2700X about 45% more | at launch (2018) |
| Ryzen 7 2700X | as low as US$200 | late 2019 |
| Ryzen 5 2600 (non-X, as spoken) | around US$115 | late 2019 |

## Background from older HUB tests (recap, no new data)

| Claim | Number |
|---|---|
| Earlier 8700K vs 2700X core-disabled test | 4-core 8700K vs 6-core 2700X: 8700K still won |
| Cores Zen+ needed to outpace Coffee Lake | 100% more cores (2-core 8700K vs 4-core 2700X), with the game using all of them |
| "Does multitasking hurt gaming FPS?" (3 years earlier) | found no evidence that 8 cores help when gaming while multitasking |
| Hypothetical used to explain utilization | 5950X at 100% utilization and just over 100 FPS would make 6/8 cores struggle; at 50% utilization, 8 and possibly 6 cores work. Illustrative, not measured |

## Creator's conclusions

- Battlefield 6 can use 16 cores but does not require them; overall CPU performance matters more than core count.
- Zen 5: players cannot tell the 9600X and 9700X apart; the 9700X is up to 10% faster for 50% more money.
- Zen 3: 5600X and 5800X deliver much the same experience; no gamer, even a pro, could tell which is in use.
- Only at Zen+ does the 8-core gap become real (10-20%), yet the Ryzen 5 was still the better value.
- Within one generation, more cores help most when there is no cross-CCD latency penalty (5800X over 5600X expected, 5900X over 5600X not necessarily).
- A hypothetical 4-core 9800X3D would still beat many 6- and 8-core CPUs from the past 5 years.
- Battlefield 6 runs with consistent frame times even on a Ryzen 7 2700X.
- Full Battlefield 6 GPU and CPU benchmarks will come at the game's release.

## Relevance to the build

- Supports the 6-core Ryzen 5 7500F/7600 choice for 1080p/1440p: on current architectures the 8-core gain in a very CPU-heavy game is 4-10%, below the 33% core increase and far below the price gap.
- The 7600X beating the 8-core 5800X by almost 40% backs "per-core speed over core count"; the 7500F/7600 are the same Zen 4 6-core design at slightly lower clocks (general knowledge).
- The 9700X/9600X gap was measured on an RTX 5090; with a mid-range GPU at 1440p the gap should shrink further as the GPU becomes the limit (inference).
- For the 7600X3D vs 7800X3D question, this video suggests the 2 extra cores alone are worth up to about 10% in the hardest CPU case; the X3D cache itself is not tested here (inference from the Zen 5 pair, not measured on X3D parts).
- Only one game and the Battlefield 6 beta were tested; other games may scale differently.
- Prices are US$ and dated; Brazilian prices must be checked.
