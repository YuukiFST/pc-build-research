# 274 · Hardware Unboxed: are six cores all you need for gaming? Ryzen 5 3600 vs Ryzen 5 7600 vs Ryzen 7 7800X3D

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Are 6 Cores Really All You Need for Gaming? It Depends
- **URL:** https://www.youtube.com/watch?v=Tp-phTJBqME
- **Date:** 2024-05-11 (23 min)
- **Transcript:** `sources/transcripts/20240511_are-6-cores-really-all-you-need-for-gaming-it-depe_Tp-phTJBqME/`
- **Captions:** auto-generated (`en-orig`, unedited)
- **Sponsor:** Thermal Grizzly KryoSheet graphene pads (not tested here).

## Question

HUB's previous video compared a six-core Ryzen 5 3600 with the eight-core 7800X3D at 4K; some viewers read it as proof that six cores are too few.
This video adds the six-core Ryzen 5 7600 to the same data to show that architecture, not core count, made the gap.

## Test setup

| Item | Value |
|---|---|
| CPUs | Ryzen 5 3600 (Zen 2, 6C/12T), Ryzen 5 7600 (Zen 4, 6C/12T), Ryzen 7 7800X3D (Zen 4, 8 cores, 3D V-Cache) |
| GPUs | Radeon RX 7700 XT, Radeon RX 7900 XT, GeForce RTX 4090 |
| Resolutions | 1080p, 1440p, 4K |
| Presets | per game: low, medium, high, ultra, ultra with ray tracing (Hogwarts); low to very high (CS2) |
| Memory, board | not stated (the 7600 "utilizes faster DDR5") |
| Games | Hogwarts Legacy, Starfield, Counter-Strike 2 |

## 3600 vs 7600 specifications (as spoken)

| Item | Ryzen 5 3600 | Ryzen 5 7600 |
|---|---|---|
| Cores / threads | 6 / 12 | 6 / 12 |
| CCD | single | single |
| L3 | 32 MB | 32 MB |
| L2 | half the 7600's | 6 MB (twice) |
| Clock | 21% lower | 5.1 GHz |
| Core layout | cores split into two core complexes (CCX), with a latency penalty between them; Zen, Zen+ and Zen 2 cap a CCX at 4 cores | a single complex; Zen 3 raised the CCX to 8 cores |

## Results: Hogwarts Legacy

| GPU | Res. | Preset | 7600 vs 3600 | 7600 vs 7800X3D |
|---|---|---|---|---|
| RX 7700 XT | 1080p | low + RT | largely GPU-limited | |
| RX 7700 XT | 1080p | ultra | +21% | |
| RX 7700 XT | 1080p | medium | +58% | |
| RX 7700 XT | 1080p | low | +64% | "not a great deal slower" |
| RX 7700 XT | 1440p | all | much faster at medium and low | "next to nothing in it" |
| RX 7700 XT | 4K | ultra | both 42 FPS average; 7600 1% lows +25% | |
| RX 7700 XT | 4K | low, medium | similar 1% low gain | |
| RX 7900 XT | 1080p | ultra + RT | +50%, 1% lows +58% | |
| RX 7900 XT | 1080p | ultra | +52% | 7800X3D about 20% faster |
| RX 7900 XT | 1080p | low | up to +64% | |
| RX 7900 XT | 1440p | ultra | +51% | 7600 7% slower |
| RX 7900 XT | 4K | ultra | average: the captions say "only 3% slower" without a clear partner; 1% lows +10% | |
| RX 7900 XT | 4K | medium (well over 60 FPS) | +20% | matches the 7800X3D |
| RTX 4090 | 1080p | low + RT | +49% | |
| RTX 4090 | 1080p | (RT off) preset | +48% | |
| RTX 4090 | 1080p | low | up to +62% | |
| RTX 4090 | 1440p | ultra + RT | +51% | |
| RTX 4090 | 1440p | ultra | +46% | |
| RTX 4090 | 1440p | low | up to +63% | |
| RTX 4090 | 4K | best case | 3600 at most about 80 FPS, 7600 over 120 FPS | |

## Results: Starfield

| GPU | Res. | Preset | 7600 vs 3600 | 7600 vs 7800X3D |
|---|---|---|---|---|
| RX 7700 XT | 1080p | ultra | GPU-limited at about 60 FPS | |
| RX 7700 XT | 1080p | high | almost +20% | |
| RX 7700 XT | 1080p | medium | +44% | |
| RX 7700 XT | 1080p | low | +54% | |
| RX 7700 XT | 1440p | medium | +12% | |
| RX 7700 XT | 1440p | low | +29% | |
| RX 7700 XT | 4K | all | GPU-limited, below 60 FPS | |
| RX 7900 XT | 1080p | ultra | +50%; the 7600 does 90 FPS | roughly in line on average; X3D 1% lows almost 20% stronger |
| RX 7900 XT | 1080p | low | up to +73% | |
| RX 7900 XT | 1440p | ultra | +30% | |
| RX 7900 XT | 1440p | medium | +60% | |
| RX 7900 XT | 4K | ultra / low | comparable at ultra and high; 7600 pulls away at medium, much faster at low; GPU cap 50 FPS (ultra), 72 FPS (low) | matches |
| RTX 4090 | 1080p | ultra | a little over +60% | 7800X3D +27% |
| RTX 4090 | 1080p | low | | 7800X3D up to +37% |
| RTX 4090 | 1440p | all | much the same as 1080p (Ryzen 5 results GPU-limited as spoken) | |
| RTX 4090 | 4K | ultra/high/medium | at least +29% | 7600 starts to be GPU-limited |

The Ryzen 5 3600 is capped at about 60 FPS in Starfield whatever the GPU or settings.
The creator says upscaling would let the 7700 XT pass 60 FPS at high and ultra, but not with the 3600; no upscaled figure is given.

## Results: Counter-Strike 2

| GPU | Res. | Preset | 7600 vs 3600 | 7600 vs 7800X3D |
|---|---|---|---|---|
| RX 7700 XT | 1080p | very high | +64% | matches |
| RX 7700 XT | 1080p | medium | +145% | 7600 11% slower average, about 20% slower 1% lows |
| RX 7700 XT | 1440p | very high | +9%, 1% lows +25% | GPU-limited on Zen 4 |
| RX 7700 XT | 1440p | medium | up to +143% | |
| RX 7700 XT | 4K | very high, high | comparable | same results |
| RX 7700 XT | 4K | medium | +56% | |
| RX 7900 XT | 1080p | very high and low | +135% | |
| RX 7900 XT | 1440p | very high | +110% | |
| RX 7900 XT | 1440p | low | +135% | |
| RX 7900 XT | 4K | very high | similar average; 1% lows +14% | comparable |
| RX 7900 XT | 4K | high to low | from +40% to +140% | |
| RTX 4090 | 1080p | very high | +100% average, 1% lows +57% | 7800X3D up to +38% in 1% lows |
| RTX 4090 | 1440p | | "miles faster" | 7600 slightly slower average, "quite a bit slower" 1% lows |
| RTX 4090 | 4K | very high | +25% | |
| RTX 4090 | 4K | low | +114% | |

## Other figures spoken

| Claim | Number |
|---|---|
| Ryzen 5 5600X3D vs Ryzen 9 5950X in Cyberpunk 2077 | six-core 5600X3D 15-20% faster |
| Ryzen 5 7600 vs Ryzen 9 5950X | about 15% faster in games on average |
| Ryzen 5 7600 vs Core i9-10900K (10 cores) | "a lot faster" (no figure) |
| Ryzen 5 7600 vs Ryzen 7 5800X | equal multicore performance |
| 7800X3D vs 7600, HUB day-one review | 16% faster on average at 1080p |
| 7800X3D vs 7600, this video | up to 37% faster |
| Ryzen 5 7600 price (May 2024) | US$190 |
| Ryzen 7 7800X3D price (May 2024) | about US$370, 95% more |

## Multitasking recap (from video 273, no new data)

With a 4K YouTube video plus Discord screen sharing, "if anything it more often than not eliminates any performance advantage the eight-core processor might have had by creating a system bottleneck".

## Frame-time, stutter and latency statements

- The only latency remark is about the 3600's split CCX ("a latency penalty when talking between cores of different complexes"): core-to-core latency inside the chip, not input latency, with no figure.
- No input latency, frame-time graph or 0.1% low is spoken.

## Creator's conclusions

- "Core count, within reason, doesn't matter for gaming"; overall CPU performance does, and L3 cache plays "a very significant role".
- Saying six cores are not enough is "probably more wrong" than saying six cores are all you need; both oversimplify.
- Dual cores are out, quad cores "are on struggle street", fast six-core 12-thread CPUs still beat older parts with more cores.
- Clean test systems are representative; malware aside, a messy system should be cleaned up.
- At 4K the 7600 and 7800X3D differ little; the 7800X3D is for those who want "the best of the best".

## Relevance to the build

- **Weakens the eight-core position as stated in core count alone:** two six-core CPUs differ by up to 145% (CS2, 1080p medium), so core count does not predict gaming speed; this backs "Cache and generation outweigh the cores" in `analysis/cpu.md`.
- The eight-core 7800X3D leads the 7600 by 11% average and about 20% in 1% lows in CS2 (RX 7700 XT, 1080p medium) and up to 38% in CS2 1% lows on an RTX 4090; cache and core count are mixed in that pair, so the video does not isolate the two cores (the 7800X3D also has 3D V-Cache, spoken).
- Leaves open the item on six against eight cores of one generation at equal clock, latency in ms, 0.1% lows and background load: none is measured here.
- Prices are US$ and May 2024; Brazilian prices are in `data/prices.tsv`.
