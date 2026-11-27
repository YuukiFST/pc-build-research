# 217 · Daniel Owen: RX 9070 XT vs RTX 5070 Ti in Halo: Campaign Evolved

- **Channel:** Daniel Owen
- **Title:** 9070 XT vs 5070 Ti in Halo: Campaign Evolved
- **URL:** https://www.youtube.com/watch?v=pZOgMrqDchM
- **Date:** 2026-07-27 (13 min)
- **Transcript:** `sources/transcripts/20260727_9070-xt-vs-5070-ti-in-halo-campaign-evolved_pZOgMrqDchM/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; 1% lows are on screen but not spoken. The 9070 XT is captioned "970 XT" / "9700 XT" and the 5070 Ti "570 Ti" / "5700 XT" / "5700 Ti" at times.
- **Sponsor:** none; Gamesplanet affiliate link (10% off; the key is a Microsoft Store key from the UK store, activates in the US).
- Follow-up to the multi-GPU test in video 218; the requirements are in video 226.

## Test setup

- **Scene:** a manual run in the Scorpion tank section, with many enemy vehicles and friendly NPCs; the creator calls it one of the most demanding in the game. Not a built-in benchmark; run-to-run variance "a couple percent at most".
- **Resolution:** 1440p. Motion blur off; chromatic aberration and film grain have no in-menu toggle.
- **Upscaling:** FSR 4 vs DLSS, both at "Balanced" (the game's menu calls it "High"). Native comparisons use TAA on both.
- **Cards:** ASRock RX 9070 XT Monster Hunter Wilds Edition and Asus Prime RTX 5070 Ti, both review samples at stock.
- **CPU:** Ryzen 7 9800X3D, so results are GPU-bound.

## Results (1440p, average FPS)

| Preset | Upscaling | RX 9070 XT | RTX 5070 Ti | Lead |
|---|---|---|---|---|
| Ultra | native TAA | 58 | 61 | 5070 Ti +3 FPS (5%) |
| Ultra | Balanced (FSR 4 / DLSS) | 100 | 101 | 5070 Ti +1 FPS (1%), "a tie" |
| High | native TAA | 74 | 75 | 5070 Ti +1 FPS (1%); larger 5070 Ti lead in 1% lows (not spoken) |
| High | Balanced | 125 | 116 | 9070 XT +8%; also leads 1% lows |
| Medium | native TAA | 77 | 77 | tie |
| Medium | Balanced | 129 | 118 | 9070 XT +11 FPS (9%) |
| Low | native TAA | 82 | 82 | tie |
| Low | Balanced | 136 | 127 | 9070 XT +9 FPS (7%) |

### Preset scaling on the RTX 5070 Ti (1440p native TAA)

| Change | FPS | Gain |
|---|---|---|
| Ultra to low | 61 to 82 | 34% |
| Ultra to high | 61 to 75 | 23% |
| High to medium | 75 to 77 | 2 FPS (3%) |
| Ultra native to ultra DLSS Balanced | 61 to 101 | 66% |

### Prices (US market, July 2026)

| GPU | Price |
|---|---|
| RX 9070 XT | US$700 and up |
| RTX 5070 Ti | US$950 and up ("nearly $1,000") |

## Creator's conclusions

- **High is the sweet spot** preset, as in most Unreal Engine 5 games; medium and low add little. Resolution scaling gives more than any preset drop.
- The 5070 Ti has a slight edge at ultra; at lower presets native is a tie, and the 9070 XT scales better with upscaling (7-9% ahead). FSR 4 vs DLSS image quality differs slightly; DLSS usually has an edge, but FSR 4 closed most of the gap.
- How he would play: high + upscaling, both near 120 FPS (9070 XT +8%).
- At US$700 vs US$950 for about the same performance in this game, the price gap is large. Only one game.
- Disappointed that the PC version lacks split-screen co-op (consoles have it).

## Relevance to the build

- Supports the **RX 9070 XT over the RTX 5070 Ti**: equal or faster with upscaling in this game for about 26% less in the US (the Brazil gap is larger, ~48%, per the analysis).
- At 1440p in a demanding scene, the 9070 XT gets 74 FPS native high and 125 FPS high + FSR 4 Balanced. A 9070 GRE (about 20-25% slower than the 9070 XT, inference from other notes) should stay above 60 native high and near 100 with upscaling (inference, not tested).
- Mid-range results (RX 9060 XT 16GB, RTX 3060, CPU limit on a Ryzen 5 5600X) are in video 218.
