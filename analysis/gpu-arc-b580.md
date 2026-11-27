# Arc B580 (rejected)

Reference for a rejected card: the Arc B580 is in no build ([gpu.md](gpu.md)).
It stays here because the launch data is evidence, and because a price change could reopen it.

## Why it left the picks (2026-11-19)

The user judges the Arc B580 too weak for current games, and the evidence already recorded here points the same way:

| Evidence | Source |
|---|---|
| About 60 FPS average at 1440p across a large game aggregate | video 15 |
| The RX 9060 XT 8GB is 15-20% faster | video 16 |
| The RX 9060 XT 8GB is 27-34% faster on the 10-game average, by CPU | video 56 |
| Upscaled comparison (the native average is B580 +14%): 7 Unreal Engine titles in the bottom 10 against the RTX 5050; Mafia: The Old Country -24%, below 60 FPS with upscaling; The Alters -13%, Arc Raiders -8 to -10% | video 57 |
| XeSS missing in some 2025 games (Kingdom Come Deliverance 2), falling back to FSR 3 / 2.2, "very bad at 1080p" | video 57 |
| Weak or broken in Gears 5 (-34%), Halo Infinite (-31%), Black Ops 6 and Rainbow Six Siege (-22%), Starfield frame times, Hunt: Showdown stutter, Skull and Bones (does not load) | videos 52, 55 |

- **The other side:** ScatterVolt ranks the B580 top of S tier as the "budget hero" at about US$300 (video 15), and HUB found the choice against a US$270-300 9060 XT 8GB "difficult" after driver 7028 (video 56).
  That verdict is about value at a US$250-300 budget; this build's floor is now the RX 9060 XT 16GB.
- **Brazil, 2026-11-19:** B580 from R$ 2,349.99 (ONIX) vs R$ 3,999.99 for the 9060 XT 16GB, 70% more (sheet 02).
  The B580 stays only as a last resort for a budget that cannot reach the 9060 XT 16GB; the Arc B570 and RX 9060 XT 8GB leave the build too.
- The launch data below stays for reference.

## Launch data (videos 51-56)

All launch reviews tested on a Ryzen 7 9800X3D at the US$249-250 MSRP of December 2024, against the RTX 4060 (US$300) and RX 7600 (US$250).

| Measure | Result | Source |
|---|---|---|
| vs RTX 4060, 1080p | +7% (12 games); -1% (50 games) | videos 53, 55 |
| vs RTX 4060, 1440p | +14% (12 games); +20% (LTT's games); +5% (50 games) | videos 53, 51, 55 |
| vs RX 7600 | +8% at 1080p, +21% at 1440p | video 53 |
| vs RTX 5050 (Dec 2025, both US$250), 1080p | +14% native, +11% at equal render resolution, 1% lows +23% (16 games) | video 57 |
| Cost per frame at 1440p | 27% cheaper than the 4060 at launch; about 21% after the 50-game retest | videos 53, 55 |
| Ray tracing | 18-20% behind the 4060, 55% ahead of the 7600 (6 games, upscaled) | video 53 |
| VRAM (12GB vs 8GB) | The Last of Us 1440p: +29% avg, +110% 1% lows; Horizon Forbidden West 1440p: +56% avg, +113% 1% lows; 4060 frame-time spikes over 120 ms in Cyberpunk RT | videos 53, 55, 52 |
| Gaming power | 190 W rated; 141-170 W vs 121-126 W for the 4060; about 50 W over the 4060; about 135 W in Cyberpunk 1440p RT | videos 52, 53, 54 |
| Transients and PSU | 241 W spike in F1; one 8-pin; LTT recommends 600 W+ | video 51 |
| Idle power | about 35 W vs 11 W for the 4060 | video 52 |
| Temperature (Limited Edition) | GPU 62°C, memory 70°C, 2,850 MHz at 21°C ambient, closed case; hotspot never above 76°C (ambient not stated) | videos 53, 51 |

- The lead grows with resolution: it is a 1440p card more than a 1080p one (videos 52, 53, 55).
  At 1080p even a 9800X3D shows overhead in some games: Dragon Age Veilguard -15%, Space Marine 2 -16% vs the 4060 at 1080p but ahead at 1440p (video 55).
- Unreal Engine titles are a weak spot: all 7 sat in the bottom 10 vs the RTX 5050, worst Mafia: The Old Country (-24%) (video 57).
- Weak games: Gears 5 (-34%), Halo Infinite (-31%), Black Ops 6 and Rainbow Six Siege (-22%), Starfield (bad frame times), Hunt: Showdown (stutter), Skull and Bones (does not load) (videos 52, 55). Competitive shooters favour the 4060 (video 55).
- Resizable BAR is mandatory (video 51); every AM5 board supports it (general knowledge).
- Drivers at launch: 2 issues found by GN vs over 40 at the Alchemist launch (video 52); HUB rates stability "good, not flawless" and wants a 20% discount over the 4060/7600 to cover the risk (videos 53, 55).
- After the fix, HUB calls the choice between a US$250 B580 and a US$270 9060 XT 8GB "difficult", and would pick the B580 if the 9060 XT costs US$300 (video 56). In November 2026 the 9060 XT 8GB costs about US$500 (video 23); the B580 was the 1080p pick on that basis until 2026-11-19, when it was dropped (see above).
- Keep a B580 on driver 7028 or newer: the fix is per game (video 56).
- **40°C ambient:** 62°C at 21°C ambient becomes roughly 80°C at 40°C (inference). The 35 W idle draw adds heat to a hot room (inference from video 52's number).
- The sources disagree on the 8GB 9060 XT: best sub-US$300 pick in late 2025 (videos 16, 18) vs "top of C tier, overpriced" (video 15) and "basically a 5060 with x16, avoid" at US$500 (video 23) in November 2026.
  The disagreement tracks price, not performance.
- Budget cards in November 2026 (video 23): Arc A750 about US$200 (the creator's favourite budget card), Arc B570 US$290 (about US$260 on sale), Arc B580 near US$300.
