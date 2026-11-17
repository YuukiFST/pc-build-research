# 61 · Hardware Unboxed: RTX 5060 Ti 16GB vs RX 9060 XT 16GB with DLSS 4 and FSR 4

- **Channel:** Hardware Unboxed (Tim)
- **Title:** RTX 5060 Ti 16GB vs RX 9060 XT 16GB - DLSS 4 vs FSR 4 Performance Compared
- **URL:** https://www.youtube.com/watch?v=OSvyUFSIUtU
- **Date:** 2025-07-26
- **Duration:** 17 min
- **Transcript:** `sources/transcripts/20250726_rtx-5060-ti-16gb-vs-rx-9060-xt-16gb-dlss-4-vs-fsr_OSvyUFSIUtU/` (auto-captions, `en-orig`)

## Context and caption notes

- Follow-up to the day-one reviews: same two cards, but tested with upscaling on, since most owners use DLSS 4 or FSR 4.
- DLSS 4 and FSR 4 do not output an identical image, so the upscaled numbers are not apples to apples. Native TAA is the identical-image reference.
- The auto-captions mangle model names: "RX 960 XT", "RX960 XT" and "1960 XT" mean RX 9060 XT; "560Ti" and "RTX 560Ti" mean RTX 5060 Ti; "RX970 XT" means RX 9070 XT; "Stella Blade" is Stellar Blade; "F125" is F1 25. Context fixes these.
- The AMD driver is captioned "25.63"; the exact version string may be cut (likely 25.6.3, inference), recorded as captioned.
- The test covers 15 games, but the narration describes only 14. Assassin's Creed Shadows is named as part of the sample (and as GeForce-favoured) without narrated results.
- Per-game FPS values sit mostly on screen charts; the note records only what the narration says. Margins are "RTX 5060 Ti vs RX 9060 XT" (positive = GeForce faster).

## Test setup

| Item | Value |
|---|---|
| Resolution | 1440p only |
| Modes | Native TAA, Quality, Balanced, Performance upscaling |
| GeForce upscaler | DLSS 4 via driver override to the latest model; titles with native DLSS 4 set to Transformer in game plus latest model in driver |
| Radeon upscaler | FSR 4 via the driver toggle in every game |
| Cards | Asus Prime RTX 5060 Ti 16 GB and Asus Prime RX 9060 XT 16 GB (both factory overclocked to similar levels, similar coolers) |
| CPU | Ryzen 7 9800X3D |
| Memory | 32 GB DDR5-6000 CL30 |
| Drivers | Nvidia 577.00, AMD "25.63" (as captioned) |
| Games | 15 titles supporting both DLSS 4 and FSR 4 |

## Prices (US$, US market, July 2025)

| Card | MSRP | Asus Prime price | Premium over MSRP | Best street price quoted |
|---|---|---|---|---|
| RTX 5060 Ti 16 GB | 430 | 530 | 100 | 450 occasionally, more commonly at least 480 |
| RX 9060 XT 16 GB | 350 | 440 | 90 | 360 to 370 (Newegg) |

- Neither GPU available at MSRP in the US at the time.
- The 5060 Ti costs 25 to 30% more for a best-case 10% higher average (Quality upscaling, 1440p).

## Per-game results, 1440p (narrated)

| Game / settings | Native TAA | Quality | Balanced | Performance | Other narrated numbers |
|---|---|---|---|---|---|
| Horizon Zero Dawn Remastered (highest preset) | +3% | +1% | +2% | +2% | All within tie margin; Quality gives +19% over native on both cards |
| Ratchet & Clank: Rift Apart (highest, RT high) | +14% | +14% | +14% | +14% | 9060 XT FSR 4 Quality: 75 FPS avg |
| The Last of Us Part I (ultra) | +3% | +4% | +6 to 7% | +6 to 7% | Both over 60 FPS native; Balanced uplift over native: 37% FSR 4, 42% DLSS 4 |
| Spider-Man 2 (very high, RT very high) | +5% | +16% | +20% | not narrated | Quality uplift over native: 49% DLSS 4, 33% FSR 4; both reach 60 FPS avg with upscaling |
| The Last of Us Part II | similar avg | +5 to 7% avg (upscaled modes) | +5 to 7% | +5 to 7% | Native: 9060 XT higher 1% lows; upscaled 1% lows evenly matched |
| Ghost of Tsushima | 9060 XT "a couple of %" faster | same | same | same | Effectively a tie in every mode |
| Stalker 2 (epic) | +7% | kept within 1-2 points | same | same | 60 FPS avg reached by 5060 Ti at Quality, by 9060 XT at Balanced; 16 GB VRAM "essential" |
| Marvel Rivals (ultra) | +12% | +11% | +7% | +6% | Radeon gains at lower modes; creator suggests a lower preset for this multiplayer title |
| Kingdom Come: Deliverance II | +3% | at least +10% | at least +10% | not narrated | Quality uplift over native: 36% DLSS 4, 28% FSR 4; 5060 Ti passes 100 FPS at Balanced |
| Star Wars Outlaws | +7% | 9060 XT +10% | margin shrinks | margin shrinks | Quality uplift over native: 45% FSR 4, 22% DLSS 4 |
| Hunt: Showdown | +45% | +29% | not narrated | not narrated | 9060 XT FSR 4 Performance only matches 5060 Ti DLSS 4 Quality; 9060 XT struggles past 60 FPS |
| God of War Ragnarok | similar avg | similar avg | similar avg | similar avg | 1% lows clearly better on 9060 XT (no % narrated) |
| Stellar Blade (Fireball Beach area) | +29% | grows slightly | grows slightly | grows slightly | 1% lows at Quality: 5060 Ti +55% |
| F1 25 (ultra high, RT) | +9% avg, +28% 1% low | avg equal, +14% 1% low | not narrated | not narrated | FSR 4 scales better here |
| Assassin's Creed Shadows | not narrated | not narrated | not narrated | not narrated | Named as part of the sample and GeForce-favoured |

## 15-game geomean, 1440p

| Mode | RTX 5060 Ti vs RX 9060 XT | Average uplift over native (both cards) |
|---|---|---|
| Native TAA | +9% | baseline (games run around 60 FPS native) |
| Quality | +10% | about +30% |
| Balanced | +10% | about +45% (about +10% over Quality) |
| Performance | +9% | about +55% (8 to 9% over Balanced) |

| Comparison point | Value |
|---|---|
| Day-one 9060 XT review, 1440p, broader game set | 5060 Ti only +1% |
| Expected margin over a broader sample | single digits (creator's expectation) |
| Games reaching at least 60 FPS at Quality or Balanced, 1440p ultra | 12 of 15 |
| Typical Quality-upscaled frame rate in many games | 80 to 90 FPS |

## Creator's conclusions

- Upscaling does not change the gap: the same margin as native rendering, so no change to recommendations.
- This sample favours GeForce more than the day-one sample because it is limited to games with both DLSS 4 and FSR 4. It includes GeForce-friendly titles (Assassin's Creed Shadows, Stellar Blade) and excludes Radeon-friendly ones like Call of Duty: Black Ops 6, which lacks DLSS 4.
- Balanced is the minimum acceptable mode at 1440p with both DLSS 4 and FSR 4; Performance is more compromised visually.
- The RX 9060 XT 16 GB is still the go-to card in this price range (US$360-370 vs US$450-480+).
- The bigger difference is upscaler quality and coverage: DLSS 4 generally looks better and is more stable at 1440p, and is supported in far more games. FSR 4 support is growing, especially in 2025 releases, but misses many popular older games; against older FSR versions, DLSS is "significantly better".
- AMD needs to optimise Hunt: Showdown and Stellar Blade.

## Relevance to the build

- Supports the RX 9060 XT 16 GB as the 1440p value pick: the 5060 Ti averages +9 to 10% (this sample) for 25-30% more money (US$, July 2025).
- At 1440p ultra, Quality or Balanced FSR 4 keeps 12 of 15 games at 60 FPS or more on this class of card. Upscaling adds about 30% (Quality) to 45% (Balanced).
- Game-specific: check the user's library. Hunt: Showdown (+45% native for GeForce) and Stellar Blade (+29%, +55% 1% lows) strongly favour the 5060 Ti; Star Wars Outlaws favours the 9060 XT with upscaling (+10%).
- FSR 4 coverage is the real downside for older games (creator's claim, no count given). This matters if the user plays older titles without FSR 4.
- Tested on a Ryzen 7 9800X3D only. Results with a Ryzen 5 7500F/7600 may differ, mostly when upscaling raises frame rates toward CPU limits (inference).
- No thermal, power or noise data in this video, so it says nothing about 40°C ambient behaviour.
- Prices are US$ from July 2025; Brazilian prices must be checked separately.
- No 1080p data; 1080p upscaling uses a lower internal resolution, so image quality conclusions may not carry over (general knowledge).
