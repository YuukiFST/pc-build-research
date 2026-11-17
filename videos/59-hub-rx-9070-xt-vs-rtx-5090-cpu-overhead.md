# 59 · Hardware Unboxed: is the RX 9070 XT faster than the RTX 5090? (CPU/driver overhead)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Is The RX 9070 XT Actually FASTER Than The RTX 5090?
- **URL:** https://www.youtube.com/watch?v=1sC8eVVLFUE
- **Date:** 2026-09-15
- **Transcript:** `sources/transcripts/20260915_is-the-rx-9070-xt-actually-faster-than-the-rtx-509_1sC8eVVLFUE/` (auto-captions, `en-orig`)

## Context and caption notes

- A response video to claims that the RX 9070 XT matches or beats the RTX 5090 at high frame rates because of Nvidia's driver (CPU) overhead.
- Sponsor: MSI GeForce RTX 50 series (mentions DLSS 4.5, ray reconstruction, dynamic multi-frame generation).
- The auto-captions mangle names: "9070 XT" appears as "970 XT", "970TXT", "1970 XT" or "RX970T XT"; "native 4K" appears as "84K" or "94K"; "RTX 5090" once as "590". Context fixes these to RX 9070 XT, native 4K and RTX 5090.
- One native 1440p label in Pragmata reads "9040 and40p"; context (native 4K, then the next native step, then 1440p balanced) implies native 1440p.
- "Assassin's Creed Black Flag Reyn / Reync" is a mangled game name (probably the Black Flag remake, inference).
- The Fortnite performance-mode 1440p line says "The 9070 matches"; context says the 9070 XT.
- **No prices, power, temperatures, clocks or driver versions** are stated in the video.
- All percentages below are the RTX 5090's lead over the RX 9070 XT unless the row says otherwise. A negative-for-5090 result is written as "9070 XT +N%".

## Test setup

| Item | Value |
|---|---|
| CPU | Ryzen 7 9800X3D (all tests), "the fastest possible gaming CPU" |
| GPUs | RX 9070 XT vs RTX 5090 |
| Resolutions | Native 4K, native 1440p, 4K with Performance upscaling, 1440p with Balanced upscaling |
| Upscalers | DLSS on the RTX 5090, FSR on the RX 9070 XT |
| Settings | Each game at a high/max preset and a low/medium preset |
| Games | 11 shown; the creator says he tested "quite a few" more |
| Drivers, memory, other platform details | Not stated |

## Background numbers stated

| Claim | Value |
|---|---|
| Original overhead investigation (5 years earlier): Radeon lead over GeForce when CPU-limited | Up to, sometimes over, 30% |
| RX 5600 XT vs RTX 3080 in that study | 5600 XT faster in real-world examples on a very slow CPU; captions say "Ryzen 5400" (illegible model name) |
| RTX 3080 average lead over RX 5600 XT | About 130% |
| CPU work at 60 vs 240 FPS | 240 FPS = 4x the CPU work of 60 FPS |
| Bottleneck example | CPU capable of 240 FPS + GPU capable of 300 FPS = 240 FPS |
| Slow CPU: where a 9070 XT could match a 5090 | Likely sub-100 FPS |
| Original RTX 5090 review, 17 games | +63% over 7900 XTX at 4K, +38% at 1440p |
| Fortnite performance-mode CPU limit (9800X3D) | About 700 FPS |
| Hypothetical he rejects | 9070 XT at 500 FPS while 5090 under 400 FPS: not found with a 9800X3D; possible with a CPU captioned "Ryzen 55500" (probably Ryzen 5 5500, inference) |

## Benchmarks: high-quality presets

FPS shown as 5090 vs 9070 XT where stated.

| Game (preset) | Native 4K | Native 1440p | 4K Performance upscaling | 1440p Balanced upscaling |
|---|---|---|---|---|
| Space Marine 2 (Ultra) | +96%, 131 vs 67 | +21% | +15% | **9070 XT +7%** |
| Star Wars Zero Company (Ultra) | +63% | +31% | +22% avg; 1% lows +10% | +10% avg; 1% lows +3% |
| Doom: The Dark Ages (path tracing) | +250%; 5090 35 FPS | +89% | +178% | +160%, 122 vs 47 |
| Forza Horizon 6 (Extreme Plus RT) | +90%, 74 vs 39 | +62% | +90% | +21%; same 1% lows |
| Fortnite (DX12 Epic, Lumen + Nanite) | +93%, 87 vs 45; 1% lows +60% | +54%, 117 vs 76 | +32% avg; 1% lows +4% | +25% avg; **9070 XT 1% lows +6%** (100 vs 94) |
| Spider-Man 2 (Very High + Ultimate RT) | +162%, 76 vs 29; nearly 3x 1% lows | +58% | +96% | +15%; 5090 CPU ceiling near 110 FPS |
| Pragmata (Quality + RT) | +78%, 144 vs 81; 1% lows +68% | +49%; 5090 221 FPS | +56% | +33%; 5090 tops out at 252 FPS |
| Marvel Rivals (Ultra) | +85%, 87 vs 47; 1% lows +79% | +52%, 129 vs 85 | +46% | +35%; 5090 166 FPS |
| AC Black Flag remake (High + extended RT) | +59%, 81 vs 51; 1% lows +63% | +48%, 120 vs 81 | +50% | +35%; 5090 gains only 12 FPS over its native 1440p |
| Battlefield 6 (Overkill) | +88%, 122 vs 65; 1% lows +83% | +88%, 188 vs 100 | +83% | +74%; 5090 "well over 200 FPS" |
| Cyberpunk 2077 PL (RT Overdrive, path traced) | +200%, 36 vs 12; 3x 1% lows | +180% (FPS cut by the captions) | +163% | +126%; 5090 over 120 FPS, 9070 XT under 60 FPS |
| Cyberpunk 2077 PL (raster Ultra) | +85%, 115 vs 62 | +64% | +53% | +41%, 244 vs 173 |

## Benchmarks: low/medium presets

| Game (preset) | Native 4K | Native 1440p | 4K Performance upscaling | 1440p Balanced upscaling |
|---|---|---|---|---|
| Space Marine 2 (Low) | +44%; 5090 CPU-limited at about 140 FPS | 9070 XT ahead (no % given) | 9070 XT ahead (no % given) | **9070 XT up to +11%** |
| Star Wars Zero Company (Low) | +48% | +23%; comparable 1% lows | +11% avg; **5090 1% lows -3%** | Both just under 140 FPS; **9070 XT 1% lows +12%** |
| Doom: The Dark Ages (preset captioned "Unreal", 3rd-highest, no PT) | Almost +80%; 5090 100 FPS | +60%, 162 vs 101 | +54% | +28%; 5090 over 200 FPS |
| Forza Horizon 6 (Medium) | +41% | +11%; **9070 XT 1% lows +12%** | +22% avg; same 1% lows | Avg "much the same"; **9070 XT 1% lows +16%** |
| Fortnite (Performance mode, no upscaling available) | +45%, 694 vs 478; **9070 XT 1% lows +9%** | **9070 XT +3% avg, +5% 1% lows**; CPU limit about 700 FPS | not tested | not tested |
| Spider-Man 2 (Medium, no RT) | +74%, 183 vs 105 | 5090 flat at 248 FPS | 5090 flat at 248 FPS | 9070 XT within 9% avg; 5090 1% lows +39% |
| Pragmata (Performance) | +85%, 200 vs 108 | +51% (label garbled, see notes) | not stated | +50%; 5090 374 FPS; 1% lows +53% |
| Marvel Rivals (Low) | +86%, 145 vs 78 | +62%; 5090 252 FPS | not stated | +37%; 5090 over 320 FPS; 1% lows +29% |
| AC Black Flag remake (Ultra Low) | +46%, 130 vs 89 | +30% | not stated | +27%; 1% lows +9% |
| Battlefield 6 (Medium) | +57%, 166 vs 106 | +40% | not stated | +19%, 242 vs 204; 1% lows +21% |

The Doom preset is captioned "Unreal"; the creator calls it the third-highest preset, so the real preset name is illegible in the captions.

## 11-game averages

| Settings | Native 4K | Native 1440p | 4K Performance upscaling | 1440p Balanced upscaling |
|---|---|---|---|---|
| High quality | +105%, 78 vs 38; 1% lows +114% | +61%; 9070 XT 72 FPS | +68% | +40% |
| Low quality | +64%, 144 vs 88; 1% lows +63%, 114 vs 70 | +36%, 204 vs 150 | +36%, 193 vs 142 | +19%, 224 vs 189 |

The creator also cites "a jump from 104 FPS to 146 FPS" alongside the +105% (4K) vs +40% (1440p Balanced) contrast. He does not say which card or column these belong to; 146/104 = 1.40 matches the 1440p Balanced margin, so they are probably the high-quality 1440p Balanced averages (9070 XT 104, 5090 146), an inference.

## Creator's conclusions

- The 9070 XT is "not even close" to the RTX 5090: the 5090 averages +105% at native 4K with high settings.
- With a 9800X3D, no game reached a 9070 XT match at native 4K, at native 1440p with high/ultra settings, or at 4K with Performance upscaling.
- The 9070 XT can get close or win only at 1440p with Balanced upscaling or low/medium settings, and only in a few games (Space Marine 2, Zero Company, Forza Horizon 6, Fortnite). In 7 of 11 games the 5090 stayed comfortably ahead even at 1440p Balanced with high settings.
- Most of the shrinking margin is a plain CPU bottleneck, not Nvidia overhead; the overhead shows mainly in 1% lows and at very high frame rates.
- In many games the 5090 gained little from 1440p Balanced over native 1440p, so DLSS there serves image quality, not frame rate. DLSS and FSR both carry their own processing overhead.
- Nvidia's overhead is real but matters mainly with older or slower CPUs, not on high-end PCs.
- For competitive low-settings shooters the GPU barely matters; a "960 XT" (probably RX 9060 XT, inference) or RTX 5060 Ti pushes very high Fortnite performance-mode frame rates. A fast CPU matters more.
- A follow-up on the 9070 XT vs RTX 5070 Ti across more games, settings and CPUs was announced for later that week.

## Relevance to the build

- Supports Radeon at the user's resolutions: even with a 9800X3D, the 9070 XT's 1% lows matched or beat the 5090 in several CPU-bound 1440p cases (Forza medium +12% to +16%, Zero Company low +12%, Fortnite +5% to +9%).
- The creator says the overhead grows on slower CPUs. A Ryzen 5 7500F/7600 is slower than a 9800X3D in games (general knowledge), so the GeForce penalty on the repo's builds should be at least as large as shown here (inference). The 9070 XT vs 5070 Ti follow-up should test this directly; add it when it appears.
- 9070 XT 1440p averages over 11 games: 72 FPS native with high settings, 150 FPS native and 189 FPS Balanced with low settings. Heavy RT/path tracing at 1440p stays weak (Cyberpunk Overdrive under 60 FPS even with Balanced upscaling; Doom path traced 47 FPS).
- The RTX 5090 is pointless for 1080p/1440p competitive play on this evidence; it does not fit any of the repo's budget builds.
- No prices, power draw or temperatures: nothing here for PSU sizing or the 40°C-room margin.
