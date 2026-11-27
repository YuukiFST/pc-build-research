# 293 · Hardware Unboxed: Gears of War: E-Day, 44 GPUs

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Gears of War: E-Day | 44 GPU Benchmark
- **URL:** https://www.youtube.com/watch?v=jY1YGJxfL3E
- **Date:** 2026-10-03 (20 min)
- **Transcript:** `sources/transcripts/20261003_gears-of-war-e-day-44-gpu-benchmark_jY1YGJxfL3E/`
- **Captions:** auto-generated (`en-orig`). The game is captioned "Gears of War 8" and "ED"; the RX 9070 is often "970", the RTX 5070 Ti "50/70 Ti", the GRE "970 GRE" or "Jerey". Where a card name is garbled beyond the context, the note says so.
- Related: video 211 (Daniel Owen, beta, RX 9070 XT vs RTX 5070 Ti), video 212 (Daniel Owen, beta performance), video 203 (official requirements), video 01 (Ryzen 5 7600 vs 9800X3D on an RTX 5070 in this game).

## Test setup

- CPU: Ryzen 7 9800X3D, standard HUB test system; latest drivers. Memory not spoken.
- Built-in benchmark; 1% lows from separate monitoring software (the game reports none).
- Presets: **Ultra native**, **Ultra upscaled** and **Medium native**, at 1080p, 1440p and 4K. Ludicrous skipped: "horrible" performance for minimal visual gain.
- Upscaling (labelled upscaled below): DLSS on GeForce, FSR on Radeon and Arc; Quality at 1080p, Balanced at 1440p, Performance at 4K.
- 44 GPUs. Ambient not spoken.

## Preset scaling (1440p, RX 9070 XT vs RTX 5070 Ti)

| Step | RX 9070 XT gain | RTX 5070 Ti gain | Standing |
|---|---|---|---|
| Ludicrous | | | 5070 Ti +11% |
| Ultra | | | Virtually tied, 9070 XT +1% |
| Ludicrous to Ultra | +97% | +74% | |
| Ultra to High | +22% | +22% | Neck and neck |
| High to Medium | +11-13% (both) | | 9070 XT +3% |
| Medium to Low | +21-22% (both) | | 9070 XT just under +5% |

## Results for the build's cards (average FPS)

"—" means the card's figure is not spoken for that test.

| Card | Ultra native 1080p | Ultra native 1440p | Ultra native 4K | Ultra Quality 1080p (upscaled) | Ultra Balanced 1440p (upscaled) | Ultra Performance 4K (upscaled) | Medium native 1080p | Medium native 1440p | Medium native 4K |
|---|---|---|---|---|---|---|---|---|---|
| RX 9070 XT 16GB | 98 | 69 | 36 | 125 | 109 | 82 | 134 | 95 | 52 |
| RX 9070 16GB | 88 | — (60+ by the conclusion) | — | 124 | 106 | 76 | 126 | — | — |
| RX 9070 GRE 12GB | 76 | — | — | — | — | 63 | 106 | 73 | 39 |
| RX 9060 XT 16GB | 58 | — (same as 8GB) | 20 | 85 | 69 | 47 | 84 | 56 | — |
| RX 9060 XT 8GB | 58 | — (same as 16GB) | 16 | 85 | 69 | 47 | 84 | 56 | — |
| RTX 5070 12GB | 76 | 53 | 28 | 109 | 94 | 62 | 107 | — | 39 |
| RTX 5070 Ti 16GB | 95 | 68 | 37 | 127 | 112 | 78 | 128 | — (below the 9070 XT's 95) | 51 |
| RTX 5060 Ti 16GB | 59 | — (same as 8GB) | 21 | 87 | 73 | 46 | 83 | 56 | — |
| RTX 5060 Ti 8GB | 59 | — (same as 16GB) | 13 | 87 | 73 | 46 | 83 | 56 | — |

- **Ultra native 1440p:** a card captioned "RX 9070 Ti" (no such card; the auto-captions cut the name) sits right behind the RTX 5070 at 52 FPS. The RX 9070 GRE and RX 9070 figures at native 1440p ultra are not spoken.
- **Medium native 1440p:** the captions say a "standard RX 570" trades blows with the GRE at 73 FPS and the RTX 4070 Ti Super at 76; the auto-captions cut the card's name (RTX 5070 or RX 9070), so no figure is assigned to either.
- **Ultra upscaled 1080p:** the RTX 5070 is 15 FPS behind the RX 9070.
- **Ultra upscaled 1440p:** the RTX 5070 is 18 FPS behind the RTX 5070 Ti, behind the RTX 4070 Ti Super and RX 7900 XT.
- **Medium native 1080p:** the RTX 5070 trails the RTX 5070 Ti by 21 FPS.

## Other cards (average FPS)

| Test | Figures |
|---|---|
| Ultra native 1080p | RTX 5090 139 (+29% over 4090); RTX 4090 108; RTX 5080 102; RX 7900 XT 88; RTX 4060 Ti 16GB and 8GB 50; RX 9050 4GB 21 vs 8GB 33; RX 6650 XT and RTX 3050 below 30 |
| Ultra native 1440p | RTX 5090 111 (+37%); RTX 4090 81; RTX 5080 75; RTX 3090 49; RX 9050 4GB 14; budget cards in the mid-20s and teens |
| Ultra native 4K | RTX 5090 70 (+40%), the only card above 60; RTX 4090 50; RTX 5080 42; RX 7900 XTX 39; RTX 4080 about the 5070 Ti and 9070 XT; RTX 3090 28 |
| Ultra upscaled 1080p (Quality) | RTX 5090 162; RTX 5080 151; RTX 4090 139; RTX 4080 120; RTX 4070 Ti Super about 109; RTX 4060 Ti 16GB and 8GB 75; RX 6800 and RTX 3060 Ti about 60; RTX 5050 57; RX 9050 8GB 44; RX 9050 4GB 38 (1% low 29) |
| Ultra upscaled 1440p (Balanced) | RTX 5090 152; RTX 4090 126; RTX 5080 119; RTX 4080 about 106; RTX 4060 Ti 16GB and 8GB 61; RTX 3060 and Arc A580 40 |
| Ultra upscaled 4K (Performance) | RTX 5090 125; RTX 4090 99; RTX 5080 86; RTX 4080 76; RX 7900 GRE 63; RTX 4060 Ti 16GB and 8GB 40 |
| Medium native 1080p | RTX 5090 173 (1% low 103); RTX 5080 136; RTX 4090 135; RX 7900 XTX 126; RX 7600 49; RX 9050 4GB 37 |
| Medium native 1440p | RTX 5090 143 (1% low 100); RTX 4090 108; RTX 5080 101; RTX 4070 Ti Super 76; RTX 3050 8GB 22; RX 9050 4GB 24 |
| Medium native 4K | RTX 5090 93 (+39% over 4090); RTX 5080 58; RTX 4080 and RX 7900 XTX 50; RTX 3090 39; RTX 3050 and RX 9050 11 |

## VRAM

| Test | 16GB | 8GB | Gap |
|---|---|---|---|
| 1080p and 1440p ultra native, every upscaled test, every medium test | identical (RTX 5060 Ti, RX 9060 XT, RTX 4060 Ti) | identical | 0% |
| 4K ultra native, RTX 5060 Ti | 21 | 13 | 16GB +61% |
| 4K ultra native, RX 9060 XT | 20 | 16 | 16GB +25% |

- Steve: the game "doesn't use that much VRAM"; at 4K Performance upscaling (1080p internal) the 8GB cards recover fully.
- The 4GB RX 9050 is held back by its halved memory bandwidth more than its VRAM: the 8GB model is 35% faster at the lowest settings tested.
- No 12GB card shows a limit: the RTX 5070 and RX 9070 GRE track their usual places.

## Creator's conclusions

- "A great-looking game that's relatively easy to run"; ray-tracing noise at Ultra is the main criticism (Tim's tweaks video).
- Ultra at 1080p, 60 FPS: RX 9060 XT, RTX 5060 Ti, or older RTX 3080, RTX 4070, RX 7800 XT.
- Native 1440p ultra, 60 FPS: RX 9070, RTX 4080 or faster. With Balanced upscaling, even an RTX 4060 Ti 8GB reaches 60.
- Medium at native 1080p, 60 FPS is "very easy": RTX 3060 Ti or RX 6750 XT.
- VRAM is not a concern in this title.
- Arc performs very poorly: the B580 is often slower than the RX 9050.

## Relevance to the build

- **Answers the open item "RX 9070 GRE at 1080p in 2026 releases ... native ultra" for Gears of War: E-Day:** the GRE gets 76 FPS at native 1080p ultra and 106 at native 1080p medium, tied with the RTX 5070. The 1% lows for these cards are on screen only, so that half of the item stays open. Bears on `games-2026.md` (the "1080p: the GRE is enough, by inference" line) and `gpu.md`.
- **Native 1080p ultra for the floor card:** the RX 9060 XT 16GB gets 58 FPS, just under 60; the 9070 XT 98 and the RX 9070 88 (`games-2026.md`).
- **12GB limit:** this game shows none at 1080p or 1440p, even on 8GB; only native 4K ultra separates 8GB from 16GB. So Gears does not bear on "which setting clears the 12GB limit" (`games-2026.md` VRAM lines).
- **Native 1440p ultra:** the 9070 XT gets 69 (release build) against 60 in Daniel Owen's beta test (video 211); his 83 at high and 93 at medium compare with HUB's 95 at medium. The scenes differ (built-in benchmark vs gameplay), so this is not a like-for-like contradiction.
- **The 9070 XT and 5070 Ti tie at native ultra** (within 1-4%) and the XT leads at medium; it supports `gpu.md`'s "within 4% of the RTX 5070 Ti" line.
- The GRE's native 1440p ultra figure is not spoken; by the conclusion the RX 9070 clears 60 there, and the GRE (76 vs 88 at 1080p) likely lands in the 50s (inference).
