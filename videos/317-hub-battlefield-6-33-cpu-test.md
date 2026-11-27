# 317 · Hardware Unboxed: Battlefield 6 multiplayer CPU test, 33 CPUs

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Battlefield 6: Multiplayer CPU Test, 33 CPU Benchmark
- **URL:** https://www.youtube.com/watch?v=nA72xZmUSzc
- **Date:** 2025-10-13
- **Duration:** 14 min
- **Transcript:** `sources/transcripts/20251013_battlefield-6-multiplayer-cpu-test-33-cpu-benchmar_nA72xZmUSzc/`
- **Captions:** auto-generated (`en-orig`, unedited)
- **Sponsor:** Insta360 Link 2 4K webcam (skipped).

## Question

How do 33 CPUs perform in Battlefield 6 multiplayer, the CPU-heavy part of the game?

## Test setup

- Custom Portal bot match on Empire State (one of the most CPU-demanding maps from the open beta); the tester cannot be killed and walks the same street through the action; three-run average.
  On the lighter Liberation Peak map the 9800X3D was over 40% faster than the 14900K; on Empire State that margin halves.
- 1080p, RTX 5090, Low, High and Overkill presets.
- Memory profile loaded, everything else stock: no PBO, no 200S Boost.
- The 7800X3D was not tested (lent to another reviewer).
- Results are the most demanding section of a match: moving away from the action raised FPS by up to 50%, and maps differ.
- Most bar values are on screen only; the tables hold what is spoken.

## Overkill preset

| CPU(s) | Average FPS (as spoken) |
|---|---|
| Ryzen 7 9800X3D | 192 (fastest) |
| AM5 X3D CPUs | "almost 200" |
| Ryzen 7 7800X3D (not tested) | estimated at least 170 (usually about 10% below the 9800X3D; would be +13% vs 7600X3D) |
| Ryzen 5 7600X3D | 151 (slightly above 9950X) |
| Ryzen 7 9700X, Core Ultra 9 285K | just over 140 |
| 140 FPS group (with the two above) | 265K, 14900K, 7700X |
| 130 FPS group | 245K, 7600X, 9600X, 14600K, 12900K, 14700K |
| Ryzen 7 5800X3D | 124 (roughly matches the 7500F, weaker 1% lows) |
| Ryzen 7 5800X, Core i5 12400F, Core i9 11900K, Ryzen 5 8400F | just over 100 |
| Core i9 10900K | 5800X is 17% faster |
| Core i5 10600K | matches Ryzen 5 3600 |
| Bottom | Core i3 12100F (quad-core), then the Zen+ parts |

| Comparison | Margin |
|---|---|
| 9800X3D vs 285K | +34% |

## High preset

| Item | Value |
|---|---|
| 9800X3D vs 285K | +27% |
| Most CPUs | 138-159 FPS (about a 15% range) |
| Top of that range | 7600X3D, 9950X, 285K, 9700X, 14900K, 7700X |
| Tightly grouped | 265K, 9600X, 7600X, 14600K |
| First to fall off the pack | 12600K, 12400F |
| Worst modern CPU | Ryzen 5 8400F, matching the 5800X and 11900K |
| 10900K | closer to the 5800X |
| 10600K | matches the Ryzen 5 5600 |
| Slowest | 12100F, 2700X, 2600 |
| Ryzen 5 7400F (captioned "57400F") | 141 FPS average |

## Low preset

| Item | Value |
|---|---|
| 9800X3D vs the CPU captioned "25K" (likely the 285K) | +27% |
| Ten CPUs | 158-163 FPS, no more than 3% apart |
| Ryzen 5 7600X | comparable to the 285K |
| 7600X3D vs 7600X | barely faster; 1% lows +10% |
| 12600K, Low vs Overkill | +14% |
| Core i3 12100F, Low vs Overkill | +36% average, +49% 1% lows |
| Zen 5 X3D | little gain from Low |

## Other findings

| Item | Value |
|---|---|
| `user.cfg` core/thread trick on the 9800X3D | no performance improvement |
| 8 GB vs 16 GB RTX 5060 Ti, campaign mission 3, Overkill, 1440p Quality upscaling (upscaled) | equal for the first minutes; after about 15 min the game uses over 10 GB VRAM and the 16 GB card is over 80% faster |
| 8 GB cards at High | mostly fine with upscaling (upscaled); at Medium or Low no upscaling needed |

## Creator's conclusions

- Any modern AMD or Intel CPU plays Battlefield 6 multiplayer at high frame rates; the AM5 X3D parts are the best but not a requirement.
- The CPU captioned "8500K" (likely the 285K; the auto-captions garble it), the 14900K and 9700X still give a top-tier experience.
- Slower or older CPUs should use the Low preset: the gain is from CPU load, not only GPU load.
- The VRAM issue mostly concerns the campaign at high settings; multiplayer players tend to use lower presets.

## Relevance to the build

- Build A (9800X3D, 192 FPS) leads; build C (7800X3D) was not measured, only estimated at about 170 FPS. Build B's 7600X sits in the 130 FPS group at Overkill and 158-163 FPS at Low, close to the 285K.
- Build D's 5500X3D is not tested; the 5800X3D, a faster AM4 X3D (video 02), gets 124 FPS at Overkill, so the 5500X3D would be lower (inference). Cross-check video 270 (HUB 5500X3D review) and video 72 (6 vs 8 cores in the Battlefield 6 beta).
- The Ryzen 5 5600 matches the 10600K at High, near the bottom of modern parts; consistent with the user's rejection of the 5600 class.
- GPU result on 8 GB VRAM uses upscaling; the user judges GPUs on native rendering, so it is recorded only. See also video 280 (Battlefield 6 GPU overhead).
