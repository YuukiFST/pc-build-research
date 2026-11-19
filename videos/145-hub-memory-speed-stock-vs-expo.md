# 145 · Hardware Unboxed: is high-speed memory worth it for gaming, stock spec vs EXPO/XMP

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Is High-Speed Memory Worth It For Gaming? Stock vs. EXPO/XMP
- **URL:** https://www.youtube.com/watch?v=aD-4ScpDSo8
- **Date:** 2024-07-23 (14 min)
- **Transcript:** `sources/transcripts/20240723_is-high-speed-memory-worth-it-for-gaming-stock-vs_aD-4ScpDSo8/`
- **Captions:** auto-generated (`en-orig`).

## Test setup

- GPU: GeForce RTX 4090. Resolution: 1080p, chosen to keep the CPU as the limit ("testing at 1440p or 4K just becomes an RTX 4090 benchmark").
- CPUs: Ryzen 7 7800X3D, Ryzen 7 7700X, Core i7-14700K, Core i7-12700K.
- Memory per CPU, "base spec" (the official maximum on the vendor's spec page) vs an overclocked profile:

| CPU | Base spec memory | OC memory |
|---|---|---|
| Ryzen 7 7800X3D, Ryzen 7 7700X | DDR5-5200 (AMD's official maximum for 2x single-rank modules) | DDR5-6000 CL30 EXPO |
| Core i7-14700K | DDR5-5600 | DDR5-7200 |
| Core i7-12700K | DDR5-4800 | DDR5-6400 |

- The timings of the base-spec kits are not spoken; the price section names DDR5-5200 C40 as the base-spec kit for AMD.
- AMD's spec page lists DDR5-5200 as the maximum, while AMD's own gaming benchmarks use G.Skill DDR5-6000 CL30 with EXPO; AMD calls 6000 the sweet spot but officially supports only up to 5200.
- DDR5-6000 is "the maximum frequency that all [Zen 4] processors can achieve while still allowing for a 1:1 ratio" between memory and memory controller.

## Per-game results (OC memory over base spec, 1080p)

| Game | 7800X3D | 7700X | 14700K | 12700K |
|---|---|---|---|---|
| Baldur's Gate 3 | +3% | **+20%** | +14% | +17% |
| The Last of Us Part One | almost no change | not spoken | almost no change | +8% |
| Cyberpunk 2077 Phantom Liberty | +4% | +9% | +3% | +7%; DDR5-4800 cut its 1% lows by 14% |
| Hogwarts Legacy | +10% avg, **+21% 1% lows** | **+17% avg, +29% 1% lows** | +9% avg and 1% lows | +20% avg, +31% 1% lows |
| Assetto Corsa Competizione | +2% | 8-12% (group) | 8-12% (group) | 8-12% (group) |
| Spider-Man Remastered | +9% | **+17%**, +21% 1% lows | +4% avg, 1% lows near identical | +13% avg |
| Homeworld 3 | about 9% | **+22%** | about 9% | about 9% |
| A Plague Tale: Requiem | not spoken | +16% | +4% | not spoken |
| Counter-Strike 2 | +3% | +6% | +4% | +10% |
| Starfield | almost no difference | +10% | almost no difference | +8% |
| Horizon Forbidden West | 4-5% | +12% | 4-5% | +10% |
| Hitman 3 | little difference | +6% | little difference | +10% |
| Watch Dogs: Legion | almost no difference | +9% | almost no difference | +13% |

- In Homeworld 3 the creator says the 7800X3D and 12700K saw "similar performance gains"; the 9% is the figure for "the rest".

## 13-game average (geomean, OC over base spec, 1080p, RTX 4090)

| CPU | Average FPS gain |
|---|---|
| Ryzen 7 7800X3D | **+4%** |
| Ryzen 7 7700X | **+12%** (three times the 7800X3D's gain) |
| Core i7-14700K | +4% |
| Core i7-12700K | +11% |

## Prices spoken (US, July 2024)

| Kit (32GB) | Price (US$) |
|---|---|
| DDR5-6000 CL30 | from 85; upper figure cut by the captions ("at most $15") |
| DDR5-5200 C40 (base spec) | the auto-captions cut the number ("$8") |
| Cheapest 32GB DDR5 (DDR5-4800 CL46) | the auto-captions cut the number ("$7") |
| DDR5-7200 | 115-130, "an 85% premium" over the cheapest kits |

## Creator's conclusions

- Update the BIOS and load EXPO/XMP on every new build.
- X3D processors are far less sensitive to memory: the 7800X3D gained 4% on average vs 12% for the 7700X.
- If the GPU only renders 60 FPS at the chosen settings, a CPU-and-memory combination able to deliver 100+ FPS does not help today; it does help a later GPU upgrade.
- "You really shouldn't be building a Zen 4 based system without using DDR5-6000 C30 memory", because in July 2024 it cost only a small premium over base-spec kits.
- DDR5-7200 gives results similar to DDR5-6000 CL30 on Zen 4.
- 13th/14th-gen Intel not recommended at the time because of stability issues; the 14700K data is "out of interest".

## Relevance to the build

- **This is the closest test to the build's question:** DDR5-5200 vs DDR5-6000 CL30 on a non-X3D Zen 4 CPU.
  The Ryzen 5 7600 is a non-X3D Zen 4 part like the 7700X, so it should be about as sensitive (inference).
- **CPU-bound cost of DDR5-5200:** about 12% average and up to 17-22% in some games (Hogwarts, Spider-Man, Homeworld 3, Baldur's Gate 3) at 1080p on an RTX 4090.
  With a GPU-bound RX 9060 XT 16GB or RX 9070 GRE the real loss is smaller; the creator's 60 FPS example says so directly.
- **An X3D upgrade later shrinks the gap to about 4%,** so DDR5-5200 bought now loses less once the CPU is an X3D.
- **Price argument flipped:** the creator's "always buy 6000 CL30" rests on a small premium in July 2024; in Brazil in November 2026 the CL30 kit costs R$ 1,310 (31%) more than the DDR5-5200 CL40 kit (sheet 02).
