# 147 · eTeknix: Ryzen 7000 and Alder Lake with DDR5-5200 vs DDR5-6000

- **Channel:** eTeknix
- **Title:** Ryzen 7000 Series - Is Faster Memory BETTER?? [5200MHz Vs 6000MHz]
- **URL:** https://www.youtube.com/watch?v=OR54YZMZ0mc
- **Date:** 2022-10-04 (19 min)
- **Transcript:** `sources/transcripts/20221004_ryzen-7000-series-is-faster-memory-better-5200mhz_OR54YZMZ0mc/`
- **Captions:** the default run reported `no-captions`; the `--lang en` rerun fetched an `en` track. Some percentage signs are lost ("a 5 increase", "around 53").

## Test setup

- CPUs: Ryzen 9 7900X, Ryzen 5 7600X, Core i9-12900K, Core i5-12600K.
- GPU: Zotac GeForce RTX 3090 Trinity, Resizable BAR on, driver 516.94. Captured with CapFrameX 1.6.9.
- Boards: Gigabyte Aorus X670E (BIOS 813b) and MSI Z690 Unify (BIOS 7D28v17).
- Memory: Corsair Dominator Platinum RGB 32GB DDR5-5200 (XMP) vs G.Skill Trident Z5 Neo 32GB DDR5-6000 (EXPO, supplied by AMD). Both at their default profiles; timings not spoken.
- Game resolution not spoken.

## Productivity and synthetic results (6000 over 5200)

| Test | 7900X | 7600X | 12900K | 12600K |
|---|---|---|---|---|
| SuperPi | "decent" time saved | smaller gain | smaller gain | smaller gain |
| wPrime 1024M | 5% longer (worse) | slightly faster | skewed by E-cores | skewed by E-cores |
| 7-Zip compression / decompression | +6.9% / +2% | not spoken | about 11% / about 2% (as captioned) | not spoken |
| AIDA64 read | +12% | +0.8% | about +14% | about +14% |
| AIDA64 write | +8.7% | +16% | +13-14% | +13-14% |
| AIDA64 copy | +12% | +3.5% | +14-15% | +14-15% |
| AIDA64 latency | about -14% | -8 to -9% | about -14% | -8 to -9% |
| Blender | under +0.5% | under +0.5% | under +3% | under +3% |
| Single / multi-core test after Blender (name not spoken) | decrease (timings) / declining | about flat | under +2% multi | under +2% multi |
| Corona | no change | 1 s faster (margin of error) | a few seconds faster | a few seconds faster |
| Corona rays per second | under +1% | +1.8% | +4.8% | +6.7% |
| KeyShot viewer | +0.2% | +0.4% | about +2.4% | +3.6% |
| V-Ray | -1.4% | margin of error | +2.9% | +2.5% |
| 3DMark Fire Strike physics / overall | decrease | under +1% | just over +7% / +4.6% | about flat |
| 3DMark Time Spy overall | **+10.8%** | +4% | just under +5% | just under +1% |
| Geekbench single core | about +0.8% | about +0.8% | +6.3% | +1.3% |
| Geekbench multi core | +5.6% | +2.2% | +6% | just over +7% |
| PCMark 10 | +7.6% | +5.2% | +13% | +9.6% |
| Google Octane | lower | higher | lower | higher |
| Mozilla Kraken | under +2% | under +2% | under +2% | under +2% |
| WebXPRT | +1.5% | no change | +2.3% | about +2.4% |

## Game results (6000 over 5200)

| Game | 7900X | 7600X | 12900K | 12600K |
|---|---|---|---|---|
| Assassin's Creed Valhalla | less than 1% | less than 1% | not spoken | +1% |
| Cyberpunk 2077 | not spoken | **+8.3%** (passes the 7900X) | not spoken | +6.9% (fastest overall) |
| F1 22 | higher average, 1% lows slightly lower | small increase | +3.7% | about -15% (suspected bug, repeated on retests) |
| Far Cry 6 | about +2% | +0.8% | about +2% | about +2% |
| Forza Horizon 5 | not significant | not significant | not spoken | +4.3% |
| Horizon Zero Dawn | about +2%; 1% lows up to +4.5% (by CPU) | about +2% | not spoken | not spoken |
| Microsoft Flight Simulator | consistent gains; 1% lows **+10%** | passes the 7900X | just under +7% (largest) | consistent gains |
| Red Dead Redemption 2 | dip | increase | dip | increase |
| Shadow of the Tomb Raider | dip | dip (largest) | dip | dip |
| Watch Dogs: Legion | +5.7% | not spoken | **+8%**, 166 FPS | not spoken |

## Overall game average (6000 over 5200)

| CPU | Change |
|---|---|
| Ryzen 9 7900X | about +1.9% |
| Core i9-12900K | about +1.9% |
| Ryzen 5 7600X | **about +0.4%** |
| Core i5-12600K | about -1% |

## Prices and cost per frame

- Moving from a DDR5-5200 kit to a DDR5-6000 kit cost "around 53" more on average in both the UK and the US (the captions drop the currency); the creator elsewhere says "save over 50".
- A Ryzen 7 7700X cost "only 33" more than the 7600X at the time.
- Cost per frame (CPU plus memory) favoured DDR5-5200 on every CPU, in the UK and the US.

## Creator's conclusions

- Faster memory helps, but the extra cost for 1.9% at best is not worth it; "buy what is within your budget".
- Spend the difference on a better CPU, a faster SSD or the GPU.
- AMD's 6000 "sweet spot" claim balances performance and price but ignores pricing in the calculation.

## Relevance to the build

- The closest CPU here to the Ryzen 5 7600 is the 7600X, which gained only about 0.4% on average from DDR5-6000, with +8.3% in Cyberpunk as the largest single gain.
- This disagrees with video 145 (7700X +12%), most likely because eTeknix used an RTX 3090 at an unstated resolution, leaving the GPU as the limit more often, and launch BIOS on both platforms (inference).
  Both sides go into the analysis.
- The cost argument matches the build's situation: in Brazil the DDR5-6000 CL30 kit costs R$ 1,310 more than DDR5-5200 CL40 (sheet 02).
