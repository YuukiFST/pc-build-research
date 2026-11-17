# 63 · Hardware Unboxed: RX 9070 XT vs RTX 5070 vs RX 9070 with DLSS 4 and FSR 4

- **Channel:** Hardware Unboxed
- **Title:** RX 9070 XT vs RTX 5070 vs RX 9070 - DLSS 4 vs FSR 4 Performance Compared
- **URL:** https://www.youtube.com/watch?v=YWUqsqcM4Hs
- **Date:** 2025-10-25
- **Duration:** 21 min
- **Transcript:** `sources/transcripts/20251025_rx-9070-xt-vs-rtx-5070-vs-rx-9070-dlss-4-vs-fsr-4_YWUqsqcM4Hs/` (auto-captions, `en-orig`)

## Context and caption notes

- Follow-up to a HUB video from the previous week (RTX 5070 vs RX 9070 with upscaling), which found the RX 9070 13% faster on average with DLSS 4 / FSR 4 Quality.
  That earlier video is not in this repo.
- Goal: performance at 1440p in realistic upscaled settings, not native apples-to-apples.
  HUB warns DLSS 4 and FSR 4 do not output an identical image, so upscaled comparisons are not apples to apples.
- The auto-captions mangle model names: "9070 XT" appears as "97TXT", "970TXT", "970 XT", "1970 XT" or "9070 XD"; "9070" as "970" or "RX970"; "5070" as "570".
  Context fixes all of them to RX 9070 XT / RX 9070 / RTX 5070.
- Game names garbled in the captions: "F125" is F1 25, "The Altters" is The Alters, "Stella Blade" is Stellar Blade, "Hogsme area" is the Hogsmeade area (Hogwarts Legacy).
- The video presents per-game results mostly as percentage margins.
  Absolute FPS is spoken only for a few games; the rest of the chart values are on screen, not in the captions, and are not recorded here.
- No temperature, power, noise or clock data in this video.

## Test setup

| Item | Value |
|---|---|
| CPU | Ryzen 7 9800X3D |
| Memory | 32 GB DDR5-6000 CL30 (captions print "DDR56000 CL30") |
| RTX 5070 | MSI "Vanguard SOC" version (as the captions print it) |
| RX 9070 | ASRock Steel Legend OC |
| RX 9070 XT | Sapphire Pulse |
| Clocks | All cards set to base-spec (reference) clocks |
| Drivers | Nvidia 581.57; AMD printed as "2510.1" in the captions (presumably Adrenalin 25.10.1, inference) |
| Resolution | 1440p |
| Modes | Native TAA, Quality, Balanced, Performance |
| Upscaler version | Driver global override forcing the latest DLSS 4 (Nvidia) and FSR 4 (AMD) |
| Games | 23 titles, latest game and Windows updates |

## Prices (as stated in the video, October 2025)

| Card | MSRP (US$) | US street (US$) | Australia, PC Case Gear (A$) |
|---|---|---|---|
| RX 9070 XT | 600 | 650 | 1,100 (cheapest) |
| RX 9070 | 550 | 550 | 900 |
| RTX 5070 | 550 | 550 | 950 |

| Price relation stated | Value |
|---|---|
| 9070 XT premium over 5070/9070 at MSRP | US$50, "a mere 9%" |
| 9070 XT premium at US street | US$100 (gap doubles); 18% more than the 5070 and than the 9070 |
| 9070 XT and 9070 cost per frame vs 5070, at MSRP | both 11% cheaper per frame |
| HUB threshold to recommend Radeon over GeForce on performance | 15% cheaper per frame |
| Australia: 9070 XT vs 9070 | 22% more money for 8% more performance |
| Australia: 9070 vs 5070 | 9070 5% cheaper and 13% faster |

## 23-game geomean, 1440p

| Comparison | Native | Quality | Balanced | Performance |
|---|---|---|---|---|
| RX 9070 XT vs RTX 5070 | +24% | +22% | +21% | +19% |
| RX 9070 XT vs RX 9070 | +10% | +8% | +7% | +6% |
| RX 9070 vs RTX 5070 (previous video) | not stated | +13% | not stated | not stated |

| Cross-mode finding | Value |
|---|---|
| RTX 5070 DLSS 4 Performance vs 9070 XT FSR 4 Quality | 5070 still slower (no number) |
| RTX 5070 DLSS 4 Quality vs 9070 XT native | 5070 only +7% |
| RX 9070 vs 9070 XT | about one upscaling tier slower: 9070 Balanced matches XT Quality; 9070 Performance matches XT Balanced |
| 9070 XT vs 9070 in HUB's day-one review (native) | +9% |
| 9070 XT vs 5070 spread, Quality | more than half the games at least +20%; 8 games at least +30%; some only about +10%; Stellar Blade better on the 5070 (1% lows) |
| 9070 XT vs 9070 spread | most games +5% to +12%; maximum +16%; occasionally similar |
| Typical frame rates | games at 50-70 FPS upscaled on the 5070 run at 70-90 FPS on the 9070 XT "for the most part" |

## Per-game results, 1440p

Margins are the RX 9070 XT lead.
"Q" = Quality upscaling (DLSS 4 on the 5070, FSR 4 on the Radeons).
Cells marked "not stated" were shown on screen but not spoken.

| Game | XT vs 5070, native | XT vs 5070, Q | XT vs 9070, native | XT vs 9070, Q | FPS and other notes stated |
|---|---|---|---|---|---|
| Horizon Zero Dawn Remastered | similar to Q margin | +22% | not stated | +7% | XT 120 FPS average native; upscaling "not essential" |
| Ratchet & Clank: Rift Apart (very high + RT) | +9% | +8% | +9% | +4% | 5070 and 9070 similar (previous video); XT "a little closer to 120 FPS" |
| The Last of Us Part I | +28% | +20% | +11% | +8% | DLSS 4 scales a bit better here |
| Spider-Man 2 | +16% | +4% | +5% | +3% | 5070 has better 1% lows with Q; FSR 4 less effective than DLSS 4 here |
| Assassin's Creed Shadows | +28% | +23% | +10% | +6% | Gain from Q over native: XT +13%, 9070 +17%, 5070 +18%; native barely 60 FPS |
| The Last of Us Part II | over +30% | over +30% | not stated | +3% | "150 FPS on average" with FSR 4 Q (the captions leave unclear whether this is the 9070 or the XT); both Radeons faster than most 5070 configurations |
| Ghost of Tsushima | +40% | +37% | not stated | +11% | HUB: XT the best choice for 1440p high refresh |
| Stalker 2 | +7% | +11% | not stated | +3% | 1% lows sometimes slightly better on the 9070 than the XT; one of the better GeForce results |
| Marvel Rivals (ultra) | +19% | +22% | single digits | +5% | |
| Kingdom Come: Deliverance II | not stated | +12% | not stated | +4% | Runs "super well" upscaled |
| Star Wars Outlaws | +20% | +41% | +12% | +8% | FSR 4 scales much better; XT about 90 FPS with Q vs a little over 60 FPS on the 5070 |
| Hunt: Showdown | not stated | +25% | not stated | +7% | Radeon performance issue now fixed |
| God of War Ragnarok | +32% | +35% | +13% | +10% | Very high FPS with FSR 4 Balanced (no number) |
| Stellar Blade | not stated | about tied (avg) | +9% | +5% | 5070 has much better 1% lows; one of the most GeForce-favourable games |
| F1 25 (ultra high) | not stated | +31% | not stated | +14% | XT 120 FPS vs under 100 FPS on the 5070 |
| Cyberpunk 2077 (ultra RT) | not stated | +15% (avg) | not stated | +14% (avg and 1% lows) | XT 1% lows only match the 5070: less stable frame rate |
| Hogwarts Legacy | not stated | +24% | not stated | +16% | Poor 1% lows on all cards in Hogsmeade; little gain beyond Quality |
| Borderlands 4 | +40% | +35% | not stated | +12% | XT 72 FPS with Q; the other two struggle to hit 60 FPS |
| Mafia: The Old Country (epic) | not stated | +40% | not stated | +8% | About 60 FPS (5070) to about 90 FPS (XT) with Q |
| Monster Hunter Wilds | not stated | +41% | not stated | +8% | Small gain from upscaling |
| Dying Light: The Beast | not stated | +11% | not stated | not stated | 5070 and 9070 neck and neck with Q (previous video) |
| The Alters | +20% | +24% | +12% | +8% | |
| Battlefield 6 (bot match) | +21% | +14% | not stated | +7% | 5070 "running really well" |

## Creator's conclusions

- At MSRP the RX 9070 XT is the obvious pick of the three: US$50 (9%) more for 22% more than the 5070 with Quality upscaling, plus 16 GB vs 12 GB VRAM.
- At 1440p no realistic upscaling setting lets the RTX 5070 match the 9070 XT on average; DLSS 4 Performance on the 5070 is slower than FSR 4 Quality on the XT.
- The 5070's strengths: DLSS 4 in more games, a decent DLSS 2/3 fallback (AMD falls back to the much worse FSR 3), and a stronger software feature set.
- At street prices (US$650 vs US$550) the 9070 XT costs 18% more for 22% over the 5070 and 8% over the 9070, so the **RX 9070 is the better deal right now**, in the US and in Australia.
- A 9070 XT vs RTX 5070 Ti comparison was announced as the next video.

## Relevance to the build

- Supports the **RX 9070 for 1440p high refresh**: at October 2025 street prices HUB calls it the best deal of the three, and the XT is only +6% to +10% faster across all modes.
- On the **RX 9070 XT for 4K**: this video is 1440p only, so it does not test 4K directly.
  The XT's 1440p lead over the 9070 shrinks with more upscaling (+10% native to +6% Performance), which hints that the gap depends on the GPU load (inference).
- The 9070 runs about one upscaling tier below the XT: FSR 4 Balanced on the 9070 matches FSR 4 Quality on the XT.
  That is a cheap way to close the gap at 1440p, with some loss of image quality.
- **RTX 5070 vs Radeon:** the 5070 with DLSS 4 Quality is only 7% ahead of the XT at native, and 13% behind the 9070 at Quality.
  The 5070 wins only in GeForce-favourable titles (Stellar Blade 1% lows, Spider-Man 2 lows).
- **Frame-time caveat:** the XT's 1% lows only match the 5070 in Cyberpunk 2077 RT and trail it in Stellar Blade.
- **Prices for Brazil:** every price here is US$ or A$ from October 2025; check Brazilian street prices before applying the 18% / 11% figures.
- No temperature or power data: the 40°C-room margin cannot be judged from this video.
- CPU was a 9800X3D; with a Ryzen 5 7500F/7600, CPU-bound titles with very high upscaled frame rates (God of War Ragnarok Balanced, TLOU Part II at 150 FPS) may show smaller gaps (inference).
