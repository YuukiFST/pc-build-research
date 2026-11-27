# 275 · Hardware Unboxed: 4 vs 6 vs 8 cores, core and L3 cache scaling on Intel 10th gen

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Gaming Benchmark: 4 Core vs. 6 Core vs. 8 Cores, Core/Cache Scaling
- **URL:** https://www.youtube.com/watch?v=Cbyl4q3QFYA
- **Date:** 2021-08-28 (14 min)
- **Transcript:** `sources/transcripts/20210828_gaming-benchmark-4-core-vs-6-core-vs-8-cores-core_Cbyl4q3QFYA/`
- **Captions:** auto-generated (`en-orig`, unedited)
- **Sponsor:** none spoken.

## Question

A previous HUB video locked the Core i5-10600K, i7-10700K and i9-10900K to equal core counts and found that most of the gain from the i5 to the i9 came from the larger L3 cache, not the extra cores.
The 8700K to 10900K step adds 67% more cores and 67% more L3 cache.
This follow-up adds four-core, eight-thread configurations and a real quad-core Core i3-10105F, plus three more games, to see whether cache matters more with fewer cores.

## Test setup

| Item | Value |
|---|---|
| Board | Gigabyte Z590 Aorus Extreme |
| K CPUs | Core i5-10600K (12 MB L3), i7-10700K (16 MB L3), i9-10900K (20 MB L3), all locked at 4.5 GHz with a 45x ring bus |
| Core configurations | each K part with cores disabled to 4C/8T, plus 6, 8 and 10 cores from the earlier video |
| Core i3-10105F | 4C/8T, 6 MB L3, locked at its 4.2 GHz all-core (7% lower than the K parts) |
| Memory | DDR4-3200 CL14 dual-rank dual-channel, primary, secondary and tertiary timings set by hand (the i3 used the same kit, memory clock not adjustable) |
| GPU | Radeon RX 6900 XT (most tests); GeForce RTX 3090 for Shadow of the Tomb Raider and Watch Dogs: Legion |
| Resolution | 1080p |

Fastest Intel quad cores to date, per the creator: Core i7-7700K or a higher-clocked Comet Lake i3 such as the i3-10325, both with 8 MB of L3 (2 MB more than the 10105F).
The i3-10325 would have matched the 4.5 GHz clock, but the creator could not buy one.

## Results (RX 6900 XT unless stated)

FPS are on screen only except the two Core i3 1% lows below.

| Game | Comparison | Result |
|---|---|---|
| Rainbow Six Siege | 6 cores, 12 MB to 20 MB L3 (earlier video) | +18% |
| Rainbow Six Siege | 4 cores, 10600K to 10900K | +13% |
| Rainbow Six Siege | i3-10105F vs 4-core 10600K | 9% slower (7% lower clock) |
| Rainbow Six Siege | 4-core 10900K vs i3-10105F | +24% |
| Assassin's Creed Valhalla (ultra high) | all | heavily GPU-bound; only the i3 shows a small dip in 1% lows |
| Battlefield V | 6 cores, 16 MB to 20 MB, 1% lows | +13% |
| Battlefield V | 4 cores, 16 MB to 20 MB, 1% lows | +9% |
| Battlefield V | 4-core 10900K vs stock 10600K | comparable; 1% lows 12% better (the captions cut which part leads) |
| Battlefield V | i3-10105F 1% lows | 71 FPS, 19% below the 10600K and 30% below the 10900K |
| F1 2020 | 4 cores: 10700K vs 10900K | 3% slower |
| F1 2020 | 4 cores: 10600K vs 10700K | a further 3% slower |
| F1 2020 | i3-10105F vs 10600K | 8% slower average, 11% slower 1% lows; at most 5 points of it from clock, the creator estimates |
| Hitman | 6 cores, 12 MB to 20 MB | +9% |
| Hitman | 4 cores, 12 MB to 20 MB | +6% |
| Hitman | i3-10105F vs 10600K | 9% slower |
| Horizon Zero Dawn | 4 cores vs 6, 8 and 10 | primarily GPU-bound, four cores "weren't a great deal slower"; the i3 did "very well" |
| Cyberpunk 2077 | 6-core 10600K with 20 MB L3 (10900K at 6 cores) vs 10600K, 1% lows | +13% |
| Cyberpunk 2077 | 4 cores, 10900K vs 10600K | +12% |
| Cyberpunk 2077 | 4-core 10600K vs i3-10105F | +6% average, +19% 1% lows |
| Cyberpunk 2077 | i3-10105F 1% lows | 64 FPS |
| Cyberpunk 2077 | gap between 1% low and average | i3 56%, 10600K 39% |
| Cyberpunk 2077 | 4-core 10900K vs its 6, 8 and 10-core configurations | 25% slower |
| Shadow of the Tomb Raider | i3-10105F vs 4-core 10600K, 1% lows | 16% slower |
| Shadow of the Tomb Raider | 6 cores: 10600K vs 10900K | 13% slower on the RX 6900 XT, 15% on the RTX 3090 |
| Shadow of the Tomb Raider | 4 cores: 10600K vs 10900K | 4% slower on the RX 6900 XT; on the RTX 3090 14% slower average, 13% slower 1% lows |
| Shadow of the Tomb Raider, RTX 3090 | i3-10105F 1% lows | 54 FPS, 28% below the 10600K (16% on the Radeon) |
| Watch Dogs: Legion | 6 vs 8 cores | much the same; eight cores give "a very small performance boost" |
| Watch Dogs: Legion | 4-core 10600K vs stock 6-core | 17% slower; similar for the 10700K and 10900K |
| Watch Dogs: Legion, RTX 3090 | 4-core 10600K vs stock 6-core | 19% slower; with 6 and 8 cores the cache plays a larger role on the RTX 3090 |

The creator attributes the RTX 3090 gaps to Nvidia's driver overhead, which uses the CPU for GPU scheduling and hurts the quad cores most.

## Frame-time, stutter and latency statements

- Cyberpunk 2077: the 4-core 10900K "did play very well offering smooth and consistent performance"; the i3-10105F "did suffer from noticeable stuttering", backed by its 64 FPS 1% lows and 56% low-to-average gap.
- Cyberpunk 2077: "going to eight cores offers you no improvement in average frame rate performance or frame time performance" over six; backed by the 6, 8 and 10-core configurations scoring alike (figures on screen only).
- Frame time "can hurt" on quad cores in Battlefield V, Shadow of the Tomb Raider and Cyberpunk 2077.
- No input-latency figure is given.

## Creator's conclusions

- Cache helps less with four cores than with six: four cores are "too few cores to take advantage of the increased L3 cache".
- Comet Lake's sweet spot may be about 20 MB of L3 for six cores; the 10900K would work better with about 32 MB (his estimate).
- Quad cores are out for mid-range to high-end gaming; four cores need SMT (4C/8T).
- A decent quad core is acceptable with a GPU at or below an RX 5500 XT or GTX 1650 Super.
- A 60 FPS frame cap reduces CPU load and frame-to-frame variance and can cure stutter.

## Relevance to the build

- The only six against eight cores comparison in the video (Cyberpunk 2077, Watch Dogs: Legion, at equal clock and equal 4.5 GHz) shows no or "very small" gains; it **weakens the eight-core position**, on 2021 Intel parts and single-player games.
- Four cores do fall short (17-25% slower, stutter on a 6 MB part), so the floor of six fast cores in `analysis/cpu.md` holds (inference from Comet Lake to Zen 4).
- L3 cache moved results more than cores (up to +18% in Siege for 8 MB more at six cores), which matches "Cache and generation outweigh the cores" in `analysis/cpu.md`.
- Nvidia driver overhead widens CPU gaps on weak CPUs (SoTR, RTX 3090), consistent with videos 01 and 83.
- Leaves open: competitive games other than Siege, latency in ms, and background load.
- Dated 2021; Intel 10th gen and a 2020-era GPU set.
