# 299 · Gamers Nexus (2020): end-to-end system latency, Ryzen vs Intel, 4 to 8 cores

- **Channel:** Gamers Nexus (Steve; tests run by Patrick)
- **Title:** AMD Ryzen vs. Intel System Latency Benchmark: Best Gaming CPUs for Fortnite, CSGO, etc.
- **URL:** https://www.youtube.com/watch?v=4WYIlhzE72s
- **Date:** 2020-08-28 (24 min)
- **Transcript:** `sources/transcripts/20200828_amd-ryzen-vs-intel-system-latency-benchmark-best-g_4WYIlhzE72s/`
- **Captions:** auto-generated (`en-orig`).

## Test setup

- **What is measured:** total end-to-end system latency, from a mouse click (an LED wired into the mouse) to the first changed frame on screen, in ms.
- Camera: 1,000 FPS, pointed at a **1080p 240 Hz** monitor; frames counted by hand. 80 to 90 passes per CPU per game (80 in CS:GO, 90 in Fortnite and Rocket League).
- Resolution: 1080p, 100% resolution scale. V-Sync and G-Sync off. Frame rate uncapped in every game except Overwatch.
- Motherboard (AMD): Gigabyte X570 Master; the mouse in the CPU-attached BIOS-flash USB port, not the chipset. The Intel board is not named.
- Memory: G.Skill Trident Z DDR4-3200 CL14 with tuned timings on three CPUs; the i3-10100 on a DDR4-3000 CL15 kit run at **2,666 MHz**, the speed its boards allow.
- GPU: not spoken.
- Ambient temperature: not spoken (irrelevant to latency).
- The scenarios are CPU-to-CPU comparisons, not simulated gameplay; Fortnite was run alone in Battle Lab because multiplayer loads are not repeatable.
- The test responds to a community theory that Ryzen's I/O die adds input latency.

## CPUs (August 2020)

Core and thread counts are general knowledge, not spoken in the video.

| CPU | Cores / threads | Architecture | Price spoken |
|---|---|---|---|
| Core i5-10600K | 6 / 12 | Intel Comet Lake, monolithic | about US$300 |
| Ryzen 7 3700X | 8 / 16 | Zen 2, chiplet with I/O die | the "comparable US$300 part" |
| Ryzen 3 3300X | 4 / 8 | Zen 2, chiplet with I/O die | not spoken |
| Core i3-10100 | 4 / 8 | Intel Comet Lake | not spoken |

## Results: average end-to-end latency (ms)

| Game, settings | i5-10600K (6C) | R7 3700X (8C) | R3 3300X (4C) | i3-10100 (4C, DDR4-2666) |
|---|---|---|---|---|
| CS:GO, de_dust2, no bots, AWP scope, fps_max 999, shadows very low | **19.99** (SD 4.97; histogram average quoted as 19.9-20) | **19.16** (SD 4.6) | **20.3** | **20.8** |
| CS:GO, de_dust2, with bots (337-352 FPS average on the 3700X and 10600K) | **22.45** | **22.37** | **22.62** | **23.73** |
| Fortnite, DX12, medium, Battle Lab alone | **15.3** (SD 1.3) | **15.9** (SD 1.7) | not spoken | **18.2** |
| Overwatch, high, 300 FPS cap, triple and reduced buffering off | **19.33** | **20.7** | about tied with the 3700X | about tied with the 3700X |
| Overwatch, reduced buffering on | not spoken | not spoken | not spoken | not spoken ("didn't significantly affect performance") |
| Rocket League, high quality, cap lifted to over 700 FPS | **10.59** | **10.19** | **10.63** | **11.09** |
| Sniper Elite 4, DX12 async, high, GPU-bound | not spoken | not spoken | not spoken | not spoken (all "within run-to-run variation") |

## Minimum and maximum latency (ms)

| Test | i5-10600K | R7 3700X | R3 3300X | i3-10100 |
|---|---|---|---|---|
| CS:GO no bots, min / max | 11.18 / 28.8 | 11.4 / 27.6 | — / 29.3 | — / 31.1 |
| CS:GO with bots, min / max | 14.7 / 32.7 | 13.7 / 34 | 13.2 / 33.7 | lowest max (value not spoken) |
| Fortnite, max | **18.2**, the lowest | second | third | highest |
| Rocket League, max | tied best with the 3300X | — | tied best | — |

- CS:GO results ranged about 11-29 ms on both top CPUs, an 18 ms top-to-bottom spread; standard deviation about 4.7-5.3 ms with bots.

## Histograms (count of passes per latency bucket)

| Test | Bucket | Counts spoken |
|---|---|---|
| CS:GO no bots, 10600K | most at 22.5-25 ms | 16 entries there; next 12.5-15 and 17.5-20 ms |
| CS:GO no bots, 3700X | — | a few more at 15-18 ms and more at 18-23 ms |
| CS:GO with bots (3 ms buckets) | 13-16 ms | 3700X 3, 10600K 8 of 80 |
| CS:GO with bots | 16-19 ms | tied |
| CS:GO with bots | 19-22 ms | 3700X 23, 10600K 14 |
| CS:GO with bots, 3300X vs 10100 | 13-16 ms | more on the 3300X; the auto-captions garble the counts ("at 10 to 3"); level after that |
| Fortnite (2 ms buckets), 10600K vs 3700X | 12-16 ms | more on the 10600K; more on the 3700X at 16-20 ms |
| Fortnite, 3300X vs 10100 | 14-16 ms | 25 vs 5 |
| Fortnite, 3300X vs 10100 | 16-18 ms | 49 vs 36; the 10100 has more at 18-22 ms |
| Overwatch, 10600K vs 3700X | 10-14 ms | more on the 10600K; even at 14-18 ms; the 3700X has more spikes at 24-26 and 28-30 ms |
| Rocket League (90 each), 10600K vs 3700X | 8 ms | the 3700X has about twice as many; a few more at 9 ms; the 10600K leads after; the slowest result is the 3700X's |

## Other figures

- Overwatch: all four CPUs averaged 300 FPS at the cap; the 10600K had the best 1% and 0.1% lows and the 10100 the worst (values not spoken). Hardware info showed low GPU load and high load across several CPU cores.
- Overwatch's slider maxes at 300 FPS; config edits allow 400, which was not used.
- Rocket League: one or two busy CPU cores, GPU load high but never in the 90s %.
- Fortnite: the 10100's extra 3 ms might matter to a professional player, "unlikely to be too noticeable to most".
- About 10-14 days of manual work for the test.

## Creator's conclusions

- **No architecture effect:** the 10600K and 3700X are "indistinguishable in nearly every test"; no I/O-die penalty appears.
- **Latency follows frame rate:** "the higher fps part is producing the lower latency number".
- The i3-10100 was the most consistently behind its rival, the 3300X.
- CPU-heavy games (e.g. Total War: Three Kingdoms) or a full Fortnite match could widen the gaps, with "about the same hierarchy" plus a few ms; not tested.
- A felt difference after an upgrade is usually the whole new system, not the CPU alone.

## Core count against latency

- **Six against eight cores:** the six-core i5-10600K matches or beats the eight-core Ryzen 7 3700X in latency in every game: -0.6 ms in Fortnite, -1.4 ms in Overwatch, +0.8 ms in CS:GO without bots, +0.4 ms in Rocket League, all within the stated error (standard deviation 1.3-5 ms).
- **Four against eight cores:** the four-core 3300X sits within about 0.3-1.1 ms of the 3700X in CS:GO and Rocket League.
  The one gap outside error is the four-core i3-10100 in Fortnite, 18.2 ms against 15.3-15.9 ms, and that CPU also ran slower DDR4-2666 memory.
- **What it cannot show:** the parts are 2020 Zen 2 and Comet Lake chips, so the six-core and eight-core pair differ in architecture, clock and cache, not only in cores.
  No pair shares a generation and clock with only the core count changed, so the video does not isolate cores; it shows that a six-core 2020 CPU gave no latency penalty against an eight-core one in these games.
  Load is light: single-player, Battle Lab and bots, no background apps; a full multiplayer match is not measured.
  Zen 4 and Zen 5, and the 7600X-vs-7700X type pair the open item asks for, are not covered.

## Relevance to the build

- **Answers in part** the open item on six against eight cores for latency in competitive games ([open-items.md](../analysis/open-items.md), CPU): it is the first note that measures latency in ms per CPU, across 4, 6 and 8 cores.
  In CS:GO, Fortnite, Overwatch and Rocket League a six-core matched an eight-core within error.
- This **contradicts** the user's position recorded in [cpu.md](../analysis/cpu.md) that eight cores are the minimum for latency, on 2020 parts only; the open item stays open for Zen 4 or Zen 5 at equal clock and for loaded multiplayer.
- It also replaces the line "Latency: no note measures it by core count" in cpu.md with a 2020 data point.
- Applying the result to a Ryzen 5 7600 against a 7700X is inference: both share Zen 4 and one CCD, so the core count is the main difference there, which this video does not test.
