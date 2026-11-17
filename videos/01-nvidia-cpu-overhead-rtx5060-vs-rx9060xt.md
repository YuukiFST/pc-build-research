# 01 · Nvidia CPU overhead: RTX 5060 vs RX 9060 XT vs RTX 5070 on slow CPUs

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Using an Old CPU? An RTX 5070 Might Be Pointless (CPU Scaling Benchmark)
- **URL:** https://www.youtube.com/watch?v=JlJVLV8a8Zs
- **Date:** 2026-11-03
- **Transcript:** `sources/transcripts/20261103_using-an-old-cpu-an-rtx-5070-might-be-pointless-cp_JlJVLV8a8Zs/`

## Test setup

- GPUs: RTX 5060 8GB, RX 9060 XT 8GB, RTX 5070 12GB.
- CPUs: Ryzen 7 9800X3D, Ryzen 5 7600 (AM5, DDR5, PCIe 5.0), Ryzen 5 5600 (AM4, DDR4, PCIe 4.0), Ryzen 5 5500 (AM4, DDR4, PCIe 3.0).
- 1080p, focused on CPU limits. 10 games, about 36 passes per game (360 total).

## Per-game benchmarks

| Game | Key result |
|---|---|
| War Thunder (1080p high) | 9800X3D: 5070 35% > 9060 XT; 5060 10% > 9060 XT; all > 400 FPS. 5500: 9060 XT 8% > 5060 and 5% > 5070. |
| Marvel Rivals | 9800X3D: 5070 42% > 9060 XT; 9060 XT 6% > 5060. 7600: 5070 only 23% ahead. 5600: 9060 XT 7% > 5060; 5070 only 7% > 9060 XT. 5500: 9060 XT 20% > 5060 and 17% > 5070. |
| Space Marine 2 | 9800X3D: 5070 127 FPS (21% > 5060, 31% > 9060 XT). 7600: 9060 XT 6% > 5060 (avg), 10% (1% low), beats the 5070. 5600: 9060 XT 15% > 5060 (~20% 1% low). 5500: 9060 XT 32% > 5060 (37% 1% low), 25% > 5070. |
| Hitman WoA | 9800X3D: 5070 245 FPS (1% low 128), 9060 XT 184, 5060 181. 7600: 5070 drops 44% to 136 FPS (1% low 74); 9060 XT 138 (1% low 77). 5600 / 5500: 9060 XT 124 / 106 FPS, 7-8% > 5070. |
| Battlefield 6 | 9800X3D: 5070 251 FPS (44% > 5060, 48% > 9060 XT). 7600: all three 167-169 FPS, better 1% lows on Radeon. 5600: 9060 XT 156 vs 5070 151. 5500: GeForces 126 FPS (1% low 97); 9060 XT 143 (1% low 111), +13% avg, +14% 1% low. |
| Horizon Zero Dawn Remastered | VRAM spill plus the 5060's PCIe x8. 9800X3D: 9060 XT 27% > 5060 (47% on 1% low). 5600 (PCIe 4.0): 9060 XT up to 61% faster. 5500 (PCIe 3.0): 9060 XT more than 2x; 5060 "completely unusable", constant stutter. |
| Gears of War E-Day | 9060 XT: 72 FPS on 9800X3D, 7600 and 5600; 70 on 5500. 5070: 97 (9800X3D), 96 (7600), 79 (5600), 67 (5500). On 5500: 1% low 53 (9060 XT) vs 45 (5070), +18%; +36% over the 5060. |
| Hogwarts Legacy | 9800X3D: 5070 133, 9060 XT 103, 5060 99. 7600: 5070 drops to 76; 9060 XT 91 (+20%). 5600: 9060 XT 76 vs 5070 68 (+12%; +17% over 5060). 5500: GeForces 60; 9060 XT 73 (1% low 44), up to 26% faster. |
| CoD Modern Warfare 4 | 9800X3D: 5070 237, 9060 XT 195, 5060 173. 7600: the 5070 lead shrinks to 16 FPS. 5600: 9060 XT 187 vs 5070 175; 1% low 133, up to 16% faster. 5500: 9060 XT 167 FPS, 1% low at least 31% higher. |
| Stalker 2 | 9800X3D: 5070 120, 5060 86, 9060 XT 82. 7600: 5070 102. 5600: all three 75-78. 5500: 9060 XT 73 vs 5070 65 (+14%); 1% low 61 vs 52 (+20%). |

## 10-game average

| CPU | RX 9060 XT vs RTX 5060 | Note |
|---|---|---|
| Ryzen 7 9800X3D | +2% | 5070 36-39% above both |
| Ryzen 5 7600 | +8% (larger on 1% lows) | 5070 only 16% > 5060 and 7% > 9060 XT |
| Ryzen 5 5600 | up to +17% (the conclusion quotes 12%) | 9060 XT matches the 5070 |
| Ryzen 5 5500 | +24% avg, +36% 1% low | 9060 XT 12% > 5070 (14% on 1% lows) |

## Creator's conclusions

- The CPU overhead comes from Nvidia's architecture/driver: it hits every GeForce, Intel CPUs included.
- It is unrelated to Smart Access Memory / Resizable BAR.
- The Ryzen 5 5500 (about US$90) games like a Ryzen 5 3600 and has PCIe 3.0 only. The Ryzen 5 5600 costs about US$150.
- An i5-10400F would behave like the 5500.
- With an old or slow CPU, a Radeon GPU is the better buy: 20-30% more in some games.
- In competitive shooters (CS, Apex, Valorant, Fortnite) the CPU matters more than the GPU.

## Relevance to the build

- Supports **RX 9060 XT over RTX 5060**.
- The RTX 5060 runs PCIe x8: on AM4 / PCIe 3.0-4.0 it collapses once VRAM spills.
- With a Ryzen 5 7600 the 9060 XT leads by 8% and nearly matches the 5070.
