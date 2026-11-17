# 64 · Hardware Unboxed: RTX 5070 Ti vs RX 9070 XT with DLSS 4 vs FSR 4 at 1440p

- **Channel:** Hardware Unboxed
- **Title:** RTX 5070 Ti vs RX 9070 XT - DLSS 4 vs FSR 4 Performance Compared
- **URL:** https://www.youtube.com/watch?v=uDligqbbPGs
- **Date:** 2025-11-02
- **Transcript:** `sources/transcripts/20251102_rtx-5070-ti-vs-rx-9070-xt-dlss-4-vs-fsr-4-performa_uDligqbbPGs/`
- **Captions:** auto-generated (`en-orig`). They garble model names ("RX970", "570 Ti", "1970 XT", "97TXT", "570HI"); this note maps them to RX 9070, RTX 5070 Ti and RX 9070 XT from context, and flags the one place where the mapping is uncertain.

## Test setup

- GPUs: MSI RTX 5070 Ti Ventus 3X OC, Sapphire Pulse RX 9070 XT. Earlier data in the series: MSI RTX 5070 Vanguard SOC, ASRock RX 9070 Steel Legend OC.
- All GPUs set to base spec clocks (factory overclocks removed).
- CPU: Ryzen 7 9800X3D. Memory: 32 GB DDR5-6000 CL30.
- Drivers: Nvidia 581.57, AMD 25.10.1. Latest game and Windows updates at test time.
- Global override enabled in both driver utilities to force the latest DLSS 4 and FSR 4 versions.
- Focus is **1440p** output with Quality, Balanced and Performance upscaling, plus native 1440p.
- The creator stresses DLSS 4 and FSR 4 do not output an identical image, so the comparison is not apples to apples.
- **The video speaks no absolute FPS figures per game**, only percentage margins. No power, temperature, noise or clock data.

## Prices

| Card | MSRP (US$) | Street price quoted (US$, Nov 2025) | Australia (A$, Nov 2025) |
|---|---|---|---|
| RTX 5070 Ti | 750 | 750 (several base models in stock, e.g. Newegg) | 1,400 lowest |
| RX 9070 XT | 600 | 650 (US$50 over MSRP) | 1,100 |
| RX 9070 | 550 | 550 | 900 |

| Price relation (as stated) | Value |
|---|---|
| 9070 XT cheaper than 5070 Ti at MSRP | 20% (5070 Ti 25% more expensive) |
| 9070 XT cheaper than 5070 Ti at current US street (US$100 gap) | 13% |
| 5070 Ti over RX 9070, US | 36% more expensive, US$200 gap |
| RX 9070 cost per frame vs 5070 Ti (Quality upscaling, 1440p) | 20% cheaper per frame |
| 5070 Ti over RX 9070, Australia | 55% more expensive |
| 5070 Ti over 9070 XT, Australia | 20% saving for the 9070 XT (the creator says this matches the US MSRP gap) |

## Per-game results, 1440p (RTX 5070 Ti vs RX 9070 XT)

Positive values mean the 5070 Ti is faster; negative mean the 9070 XT is faster. "n/s" = not spoken.

| Game (settings when stated) | Native | Quality | Balanced | Performance | 1% lows / notes |
|---|---|---|---|---|---|
| Horizon Zero Dawn Remastered | -4% | -6% | n/s | n/s | Little gain below Quality; 5070 Ti closest to the RX 9070 here |
| Ratchet & Clank: Rift Apart (very high, RT on) | +16% | +15% | n/s | n/s | To match, 5070 Ti uses DLSS Quality while 9070 XT needs FSR Performance |
| The Last of Us Part I | Neck and neck | +3% | n/s | up to +5% | Both about 10% ahead of the RX 9070 |
| Spider-Man 2 (RT on) | +11% | +19% | n/s | n/s | 5070 Ti +30% in 1% lows (mode implied Quality) |
| Assassin's Creed Shadows | -15% | -10% | n/s | Gap shrinks (no number) | Upscaling gives less boost than average in this title |
| The Last of Us Part II | -13% | -9% | n/s | n/s | See RX 9070 table: captions say the 9070 beats the 5070 Ti here |
| Ghost of Tsushima | Similar to Quality | -8% | n/s | n/s | 5070 Ti only 3% faster than RX 9070 |
| Stalker 2 | +12% | +3% | n/s | n/s | 1% lows "don't push much above 60 FPS" at any setting (UE5 traversal stutter) |
| Marvel Rivals | +4% | +5% | n/s | About equal | |
| Kingdom Come: Deliverance 2 | +10% | +12% | n/s | n/s | 1% lows much closer with upscaling (9070 XT more consistent); natively the 5070 Ti also leads 1% lows |
| Star Wars Outlaws | +8% | -8% | n/s | n/s | Quality vs native uplift: 9070 XT +39%, 5070 Ti +18% |
| Hunt: Showdown | -3% | -3% | n/s | n/s | 5070 Ti was much faster at launch; AMD drivers closed the gap |
| God of War Ragnarök | Neck and neck | -5% | n/s | n/s | 5070 Ti up to 13% faster than RX 9070 natively |
| Stellar Blade | +29% | +27% | n/s | n/s | 5070 Ti +30% in 1% lows with Quality; no RT in this game |
| F1 25 | +6% | -2% (avg) | n/s | n/s | 5070 Ti +9% in 1% lows (Quality); creator picks 5070 Ti here |
| Cyberpunk 2077 (ultra RT preset) | +18% | +13% | n/s | n/s | 5070 Ti +24% in 1% lows (Quality); RX 9070 hovers around 60 FPS with poor frame pacing |
| Hogwarts Legacy (ultra) | 5070 Ti slightly ahead | Identical | n/s | n/s | Tie in avg and 1% lows |
| Borderlands 4 (badass preset) | Similar | -2% at most | n/s | n/s | Called a tie |
| Mafia: The Old Country | -9% | -13% | n/s | n/s | RX 9070 also slightly ahead of the 5070 Ti |
| Dying Light: The Beast | +19% | +14% | n/s | n/s | 9070 XT needs at least Balanced to approach 5070 Ti Quality; no RT in this game |
| The Outer Worlds 2 (captions: "the Altters"; title inferred) | +3% | -4% | n/s | n/s | 9070 XT tended to have better 1% lows at similar avg |
| Battlefield 6 (custom bot match, overkill preset) | +5% | +9% | +11% | n/s | 1% lows closer, 5070 Ti typically faster |

## 22-game geomean, 1440p

| Comparison | Native | Quality | Balanced | Performance |
|---|---|---|---|---|
| RTX 5070 Ti vs RX 9070 XT | +5% | +2% | +3% | +2% (1% lows very similar) |
| RTX 5070 Ti vs RX 9070 | +15% | +9% | n/s | n/s |
| RTX 5070 Ti vs RTX 5070 | +27% | +24% | n/s | n/s |

Context cited by the creator:

| Earlier Hardware Unboxed data | Result |
|---|---|
| 55-game benchmark earlier in 2025, native | 5070 Ti about 5% faster than 9070 XT (same as today) |
| Recent 9070 XT retest, 16 games, mostly raster | 9070 XT about 3% ahead of the 5070 Ti |

Distribution of per-game margins (5070 Ti vs 9070 XT):

| Mode | 5070 Ti >5% faster | Tie (within 5%) | 9070 XT >5% faster |
|---|---|---|---|
| Native | 9 games | n/s (9 by subtraction from 22, inference) | 4 games |
| Quality upscaling | 7 games | 10 games | 5 games |

Performance matches: RX 9070 with Balanced is about RTX 5070 Ti with Quality. RTX 5070 with Quality is about RTX 5070 Ti native; no DLSS 4 mode lets the 5070 match the 5070 Ti with DLSS 4.

## RX 9070 mentions

| Game | Statement |
|---|---|
| The Last of Us Part II | Captions: "the RX970 was also the faster GPU here, offering 5% more performance than the 5070 Ti upscaling". "RX970" is normally the RX 9070 in these captions; the claim that the non-XT beats the 5070 Ti by 5% is plausible given the 9070 XT leads by 9%, but the caption does not make the model certain. |
| Mafia: The Old Country | RX 9070 slightly ahead of the 5070 Ti (no number) |
| Ghost of Tsushima | 5070 Ti 3% faster than the RX 9070 |
| Cyberpunk 2077 ultra RT | RX 9070 around 60 FPS, frame pacing noticeably worse |

## Creator's conclusions

- At MSRP (US$750 vs US$600) the RX 9070 XT is "the obvious choice": same performance with upscaling, 20% cheaper.
- The 5070 Ti is still the better overall product: DLSS 4 in more titles, usually better image quality, DLSS 3/2 fallback in older games. Without FSR 4 support the GeForce card has a large image quality advantage, and the 9070 XT lacks the raw speed to compensate (it cannot run native where the 5070 Ti runs Quality).
- FSR 4 support in new releases has been very good in 2025 (Battlefield 6 day one). Players of older favorites may prefer broader DLSS support.
- Cyberpunk ultra RT: 5070 Ti 13% faster with 24% better 1% lows, for 25% more money. The RT gap matters most for path tracing, where the 5070 Ti is "somewhat usable" and much faster; the creator would not pay 25% more for that.
- At the current US$650 the 9070 XT is "okay value, but not the good value it would be if it was $600".
- The real winner is the RX 9070 at its US$550 MSRP: 5070 Ti costs 36% more for 9% more performance with upscaling, with the same 16 GB VRAM (general knowledge: both have 16 GB).

## Relevance to the build

- Supports the **RX 9070 for 1440p high refresh**: within 9% of a 5070 Ti with Quality upscaling at 1440p, 20% cheaper per frame at US MSRP.
- Adds an upscaling angle to the existing evidence (videos 42, 47, 48): at 1440p Quality the 9070 XT and 5070 Ti are effectively tied (2% geomean), closer than native (5%).
- 5070 Ti wins are concentrated in RT titles (Cyberpunk +13%, Spider-Man 2 +19%, Ratchet +15% with Quality) and two non-RT outliers (Stellar Blade +27%, Dying Light: The Beast +14%).
- Tested at 1440p only; no 4K data, so it does not test the 4K RX 9070 XT tier.
- Tested with a 9800X3D; with a 7500F/7600 the GPU gaps at 1440p upscaled may compress further (inference).
- No power or temperature data for the 40°C room.
- Prices are US$ and A$ from November 2025; check Brazilian street prices.
