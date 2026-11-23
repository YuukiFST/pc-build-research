# 171 · Hardware Unboxed: CPU/GPU scaling, 7600X vs 9800X3D on RTX 5090, 5080, RX 9070 and 9060 XT

- **Channel:** Hardware Unboxed
- **Title:** CPU/GPU Scaling: 7600X vs. 9800X3D (RTX 5090, 5080, RX 9070 & 9060 XT)
- **URL:** https://www.youtube.com/watch?v=gpN4nyftQ3M
- **Date:** 2025-07-21 (22 min)
- **Transcript:** `sources/transcripts/20250721_cpu-gpu-scaling-7600x-vs-9800x3d-rtx-5090-5080-rx_gpN4nyftQ3M/`
- **Captions:** auto-generated (`en-orig`). Charts are on screen; only spoken numbers appear below.
- **Sponsor:** Insta360 Link 2 webcam (skipped).
- Companion to video 79 (same four games and GPUs, with the 5800X3D). It is the primary source for the numbers sheet 14 took from NoobFeed.
- Captions write "RX970" for the RX 9070 and "9060 XT6 GB" for the 9060 XT 16GB.

## Test setup

- 4 games, medium and ultra, 1080p / 1440p / 4K, 4 GPUs, 3-run average. Memory not spoken.
- The creator says the 7600X represents the 7500F, 7600, 9600 and 9600X.

## Games (9800X3D over 7600X)

| Game, preset, resolution | RTX 5090 | RTX 5080 | **RX 9070** | RX 9060 XT 16GB |
|---|---|---|---|---|
| **Siege** medium 1080p | +30% (575 vs 446 FPS) | 9800X3D -4% (1% lows -17%) vs the 5090; 7600X about the same | **9800X3D -10% vs its 5080 result; 7600X +10% vs its 5080 result and +12% vs the 5090** | both just under 340 FPS |
| Siege medium 1440p | +33% | GPU-limited, both over 400 | both 356 FPS | equal |
| Siege medium 4K | equal (370 FPS) | equal | equal | equal |
| Siege Ultra Plus 1080p | +27% | +4% | equal | equal |
| Siege Ultra Plus 1440p | +5% (1% lows +9%) | equal | equal | equal |
| Siege Ultra Plus 4K | equal (238 FPS) | equal | equal | equal |
| **KCD2** medium 1080p | +37% | +11% (1% lows +22%) | equal | equal |
| KCD2 medium 1440p | +24% | equal (1% lows +17%) | equal, about 150 FPS | equal |
| KCD2 medium 4K | +2% (1% lows 6%) | equal | equal | equal |
| KCD2 ultra 1080p | +15% (225 FPS) | 1% lows +9% only | equal | equal |
| KCD2 ultra 1440p | not spoken | equal | equal | equal |
| KCD2 ultra 4K | equal, just over 120 FPS | equal | equal | equal |
| **Marvel Rivals** medium 1080p | almost +40% | +7% | **equal** | equal |
| Marvel Rivals medium 1440p | +18% | equal | equal | equal |
| Marvel Rivals medium 4K | +5% (1% lows +13%) | equal | equal | equal |
| Marvel Rivals ultra 1080p | +21% (1% lows +26%) | equal | equal | equal |
| Marvel Rivals ultra 1440p | +5% | equal | equal | equal |
| Marvel Rivals ultra 4K | 90 FPS | 59 | 44 | 27 |
| **Space Marine 2** medium 1080p | +41% (130 vs just over 90 FPS) | same | similar | +22% |
| Space Marine 2 medium 1440p | over +40% | over +40% | +31% | equal |
| Space Marine 2 medium 4K | +43% | +17% | equal | equal |
| Space Marine 2 ultra 1080p | +41% | +39% | +33% | about equal |
| Space Marine 2 ultra 1440p | +37% | +36% | +13% | equal |
| Space Marine 2 ultra 4K | +34% | equal | equal | equal |

**Siege on an RX 9070, derived:** 7600X 446 x 1.12 = about 500 FPS; 9800X3D 575 x 0.96 x 0.90 = about 497 FPS. The two CPUs tie (a calculation from rounded spoken percentages, not a spoken result).

| 4-game geomean | RTX 5090 | RTX 5080 | RX 9070 | RX 9060 XT 16GB |
|---|---|---|---|---|
| Medium 1080p | +37% | +20% | +8% | +5% |
| Medium 1440p | +29% | +10% | +7% | 0 |
| Medium 4K | +10% | +4% | 0 | 0 |
| Ultra 1080p | +26% | +10% | +8% | 0 |
| Ultra 1440p | +11% | +9% | +3% | 0 |
| Ultra 4K | +8% | 0 | 0 | 0 |

14-game day-one average: +38%. Prices (US$): 9800X3D 450, 7600X 190.

## Creator's conclusions

- The Siege benchmark is very repeatable but **less CPU-demanding than much of the real gameplay**.
- Competitive shooters are usually CPU-limited, AAA games usually GPU-limited; Space Marine 2 is the exception. GeForce CPU overhead in DX12 persists.

## Relevance to the build

- **With an RX 9070 at 1080p, the 9800X3D adds nothing over a 7600X in Siege and Marvel Rivals**, and 8% on the 4-game average, all of it Space Marine 2. The slower RX 9070 GRE leaves even less room (inference).
- It confirms sheet 14's RX 9070 figures (+8% at 1080p, +3% at 1440p ultra) from the primary source.
