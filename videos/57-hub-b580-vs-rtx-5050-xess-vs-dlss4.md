# 57 · Hardware Unboxed: Arc B580 vs RTX 5050, XeSS vs DLSS 4 at 1080p

- **Channel:** Hardware Unboxed (Tim)
- **Title:** Arc B580 vs RTX 5050 - XeSS vs DLSS 4 Performance Compared
- **URL:** https://www.youtube.com/watch?v=lLe5AP6igjw
- **Date:** 2025-12-06
- **Duration:** 29 min
- **Transcript:** `sources/transcripts/20251206_arc-b580-vs-rtx-5050-xess-vs-dlss-4-performance-co_lLe5AP6igjw/` (auto-captions, `en-orig`)

## Context and caption notes

- Head-to-head of the two US$250 cards (December 2025): RTX 5050 8 GB vs Arc B580 12 GB, focused on upscaling modes (quality, balanced, performance) plus native.
- The presenter's name is not spoken in the transcript; "Tim" is inference from the channel's upscaling series format, not from the captions.
- Caption fixes from context: "XSS"/"XCSS" = XeSS, "50/50" = RTX 5050, "Ark/ARP/RP 580" = Arc B580, "F-125" = F1 25, "Ghost of Sushima" = Ghost of Tsushima, "The Altters" = The Alters, "DS4" = DLSS 4.
- Memory cost is garbled: "about a million worth of memory" (illegible, the dollar figure is lost).
- Many per-mode FPS values sit only on screen charts; the note records only what the narration says.
- 19 games tested; 16-game average used because 3 games (Assassin's Creed Shadows, Borderlands 4, Dying Light The Beast) do not expose XeSS Ultra Quality.

## Test setup

| Item | Value |
|---|---|
| Resolution | 1080p only (community poll: 31,000 votes, 1080p 55%, 1440p 39%) |
| CPU | Ryzen 7 9800X3D |
| Memory | 32 GB DDR5-6000 CL30 |
| GeForce driver | 581.94 hotfix |
| Intel driver | "8250" (as spoken) |
| Upscalers | DLSS 4 on RTX 5050; XeSS XMX version on B580 |
| Settings | High to ultra presets per game (listed per row) |

## Upscaler scaling factors and image quality

| Item | Value |
|---|---|
| DLSS / FSR Quality scale factor | 1.5x |
| XeSS Quality scale factor (XeSS 1.3 onward) | 1.7x |
| Same render resolution | XeSS Ultra Quality = DLSS Quality; XeSS Quality = DLSS Balanced (one notch higher) |
| XeSS version | 2.1 current, XeSS 3 "coming soon"; AI model not updated since early 2024; versions 1.3 and 2.0 tested in late 2025 |
| Creator's 1080p upscaler tier list | 1. DLSS 4; 2. FSR 4; 3. DLSS 3 and XeSS XMX (close); 4. XeSS DP4A; 5. FSR 3 ("basically unusable at 1080p") |

## Per-game results (1080p)

"UQ vs Q" = XeSS Ultra Quality vs DLSS Quality (same render resolution). "Q vs Q" = same mode names. Positive % = B580 faster.

| Game (preset) | Native | UQ vs Q | Q vs Q | FPS narrated | VRAM narrated | Notes |
|---|---|---|---|---|---|---|
| Ratchet & Clank: Rift Apart (very high, RT on) | +30% | +28% | +34% | B580 60 native, over 70 with XeSS; 5050 below 60 unless Balanced | over 11 GB | XeSS can cause performance issues until game restart on B580 |
| Spider-Man 2 (max) | not narrated | not narrated | not narrated | B580 around 40 with upscaling, bad frame times | about 11 GB | DLSS 4 makes 5050 worse, with worse 1% lows; B580 poor even at medium |
| Assassin's Creed Shadows (medium) | -5 to -6% | no XeSS UQ | -5 to -6% | not narrated | under 6 GB | 5050 scales better in lower modes |
| The Last of Us Part II (very high) | +14% | +12% | +17% | not narrated | over 9 GB | 5050 OK in the pass, may suffer in longer play |
| Ghost of Tsushima (very high) | +58% | +52% | not narrated | B580 82 native | 7.7 GB peak | B580 menu glitches, fixed by restart |
| Stalker 2 (epic) | +39% | about even (Quality upscaling) | about even | not narrated | about 8.4 GB native on B580; a little under 8 GB with upscaling | 5050 native frame times bad and inconsistent per save load |
| Marvel Rivals (ultra) | 5050 higher average | 5050 higher average | not narrated | B580 just about 60 with UQ | slightly over 8 GB in part of run | 5050 1% lows significantly worse, stutter |
| Star Wars Outlaws (ultra) | +15% | +15% | +41% | B580 hits a 65 FPS wall in lower modes | up to 9 GB | 5050 Performance mode slower than other modes |
| God of War Ragnarok (ultra) | roughly equal | match | small B580 lead | not narrated | on the edge of 8 GB | B580 better 1% lows; game shows VRAM warning on 5050 |
| Call of Duty Black Ops 7 (extreme) | -6% (5050 91 FPS) | similar | +8% | 5050 91 native | can exceed 8 GB on a 12 GB card | B580 1% lows a little better; no visible texture issues on 5050 |
| F1 25 (ultra high) | not narrated | +48% (vs DLSS 4 Quality) | not narrated | not narrated | over 10 GB | "demolishing" the 5050 |
| Cyberpunk 2077 (RT ultra) | not narrated | +70% | not narrated | B580 57 with XeSS Quality | over 8 GB | 5050 "completely unplayable" even with DLSS 4 |
| Hogwarts Legacy (ultra) | not narrated | -4% ("effectively a tie") | not narrated | not narrated | over 9 GB on a 12 GB card | Low VRAM shows as missing textures, not FPS loss |
| Borderlands 4 (high) | +17% | no XeSS UQ | +14% | very high presets well below 60 | about 9 GB | |
| Mafia: The Old Country (high) | not narrated | not narrated | -24% (overall) | B580 below 60 with upscaling | under 7 GB at high | Epic crashed to desktop on 5050; B580 scales poorly in lower modes |
| Arc Raiders (epic, RT on, training ground) | -8 to -10% (general) | not narrated | not narrated | not narrated | under 6 GB | Well optimised |
| Dying Light The Beast (high) | +20% | no XeSS UQ | +27% | not narrated | about 7 GB | |
| The Alters (ultra) | -13% | -13% | -8% | not narrated | a little over 6 GB | Not VRAM limited |
| Battlefield 6 (overkill, bot match) | +39% | +49% | not narrated | B580 82 with UQ; 5050 struggles to reach 60 | over 9 GB | |

## Averages (16 games, 1080p)

| Metric | B580 vs RTX 5050 |
|---|---|
| Average FPS, native | +14% |
| Average FPS, UQ vs Q (same render resolution) | +11% |
| Average FPS, Q vs Q | +20% |
| 1% lows, native | +23% |
| 1% lows, same render resolution | +23% ("holds true") |
| Effect of dropping the 3 no-UQ games | about 1 FPS on other averages |
| Best cases (Battlefield 6, Ghost of Tsushima, Cyberpunk RT) | 40% or more faster |
| Worst cases | 5 to 10% slower in a handful; Mafia -24% |
| Unreal Engine | 7 Unreal titles in the bottom 10 of the Q vs Q chart |
| Games over 8 GB at 1080p ultra | 13 of 19 (only 6 of 19 stayed under) |

## Prices quoted

| Item | Price |
|---|---|
| RTX 5050 | US$250 (December 2025) |
| Arc B580 | US$250 (December 2025) |
| Sponsor AOC U27 G4XM | no price; 1,152 zone mini-LED, 4K 160 Hz, 320 Hz dual mode |

## Creator's conclusions

- Both are compromised products at US$250; a decade ago that price bought solid cards.
- B580 recommended "for most people": 10 to 20% faster on average and 12 GB VRAM; the margin is expected to grow at 1440p (from earlier testing, not retested here).
- The 5050 is "a medium settings card only at 1080p" in many titles because of 8 GB; VRAM limits cannot be "DLSS'd away".
- 5050 strengths: more mature drivers, better upscaling (DLSS 4 preferred "pretty much universally" over XeSS at 1080p), wider DLSS support. Its only real case is older games within 8 GB.
- B580 weak spots: Spider-Man 2, Mafia: The Old Country, Unreal Engine titles in general; XeSS missing in some 2025 games (e.g. Kingdom Come Deliverance 2), where the fallback is FSR 3 / 2.2, "very bad at 1080p". XeSS support trails even FSR 4 in 2025 releases.
- RTX 5050 has poor cost per frame vs RTX 5060; would need 12 GB and a lower price.
- Buy an entry-level GPU soon, before VRAM price increases.

## Relevance to the build

- Supports the Arc B580 as the 1080p pick: +14% native, +11% at equal render resolution, +23% 1% lows over the US$250 RTX 5050.
- High variance: check the user's own games. Unreal Engine titles, Mafia (-24%), The Alters (-13%), Arc Raiders (-8 to -10%) and AC Shadows (-5 to -6%) favour the 5050.
- Upscaling quality: XeSS XMX ranks below DLSS 4 and FSR 4 at 1080p. The RX 9060 XT 16GB (FSR 4) avoids both the 8 GB limit and the weaker upscaler (inference, the Radeon was not tested here).
- Tested only with a Ryzen 7 9800X3D, so Arc CPU overhead with a Ryzen 5 7500F/7600 is not covered here; see video 56.
- No power, temperature or noise data in this video, so nothing new for the 40°C ambient question.
- Prices are US$ December 2025; Brazilian prices must be checked separately. The warning about rising VRAM prices is the creator's forecast, not measured.
