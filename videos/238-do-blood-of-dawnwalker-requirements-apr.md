# 238 · Daniel Owen: The Blood of Dawnwalker requirements (April 2026)

- **Channel:** Daniel Owen
- **Title:** Is this for real?!? The Blood of Dawnwalker PC System Requirements Analysis
- **URL:** https://www.youtube.com/watch?v=_6kG6gKj-j8
- **Date:** 2026-04-29 (17 min)
- **Transcript:** `sources/transcripts/20260429_is-this-for-real-the-blood-of-dawnwalker-pc-system__6kG6gKj-j8/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; the chart is on screen and only partly read aloud. The game is captioned "Blood of the Don Walker".
- **Sponsor:** none spoken.
- No benchmark of the game: the first requirements chart, all at **native resolution** (no upscaling). Unreal Engine 5 open-world vampire RPG set in an alternate 14th century, from a studio co-founded by the director of The Witcher 3. The revised, lower chart from August 2026 is covered in video 209.

## Requirements (April chart, native, as spoken)

| Tier | Target | CPU | GPU | VRAM |
|---|---|---|---|---|
| Minimum | 1080p 30, low | Ryzen 7 3700X (Intel part not spoken) | RTX 3050 (8 GB version assumed), GTX 1070, RX Vega 56, Arc A580 | 6 GB |
| 1080p 60 | 1080p 60, high | Ryzen 9 7900X (Intel part not spoken) | RTX 5060, RX 6800 XT | 12 GB |
| 1440p 60 | 1440p 60, high | not spoken | RTX 4070 Ti, RX 7800 XT | not spoken |
| 1440p ultra | 1440p 60, ultra | not spoken | RTX 4080 (AMD part not spoken) | not spoken |
| 4K ultra | 4K 60, ultra | not spoken | RTX 5090 (AMD part not spoken) | not spoken |

- The chart notes that the VRAM requirement applies to every GPU; similar or faster GPUs can be used if they meet it.
- Owen assumes "ultra" is the maximum preset; he does not know whether it includes hardware Lumen.

## Spec inconsistencies raised

| Issue | Owen's reading |
|---|---|
| "RTX 5060" with 12 GB VRAM | The 5060 has 8 GB; either 8 GB is enough or the 5060 Ti 16GB was meant |
| 5060 paired with 6800 XT | 6800 XT is about 25% faster than a 5060; the 5060 Ti 16GB is a close match (6800 XT about 8% faster without RT) |
| 6800 XT to 7800 XT for 1080p to 1440p | Only 4-5% more GPU for a resolution step that needs far more |
| 5060 to 4070 Ti | About +50% on Nvidia while AMD barely moves; better AMD matches for a 4070 Ti are the RX 9070 or 7900 GRE (maybe 6950 XT / 6900 XT) |
| 6 GB to 12 GB VRAM between minimum and 1080p high | Big jump; he suspects 8 GB |
| 7900X for 1080p 60 | Far too much; consoles (closer to a Ryzen 5 3600) could not reach 60; he hopes it is a typo |

## Relative performance used (TechPowerUp chart, on screen)

| Comparison | Spoken figure |
|---|---|
| RX 6800 XT vs RTX 5060 | +25% |
| RX 6800 XT vs RTX 5060 Ti 16GB | about +8% (no RT) |
| RX 7800 XT vs RX 6800 XT | +4% (TPU), about +5% (his tests) |
| RTX 4070 Ti vs RTX 5060 | +50% |
| GTX 1070 vs RTX 3050 8GB | +12% |
| Arc A580 vs RTX 3050 8GB | +39% |

## Other Unreal Engine 5 examples (his earlier benchmarks, max settings, average FPS)

| Game, scene | Output | Mode | RTX 4080 Super | RTX 5090 |
|---|---|---|---|---|
| Silent Hill 2, foliage, hardware Lumen | 4K | native | 39 | just over 60 |
| Silent Hill 2, foliage, hardware Lumen | 4K | DLSS Quality | over 60 | 91 |
| Silent Hill 2, hardware Lumen | 1440p | native | 68 | 100 |
| Silent Hill 2, hardware Lumen | 1440p | DLSS Quality | 92 | 127 |
| Silent Hill 2, no hardware RT | 1440p | native | 80 | not spoken |
| Hellblade 2, high (max) | 4K | native | about 46 | about 76 |
| Hellblade 2, high (max) | 4K | DLSS Quality | over 70 | over 100 |
| Hellblade 2, high (max) | 1440p | native | 78 | not spoken |

- The 4080 Super and 4080 are within about 2%.

## What changed from April to August (video 209)

| Item | April chart (this video) | August chart (video 209) |
|---|---|---|
| Upscaling | none, native | Balanced on every tier |
| Minimum GPU | RTX 3050, GTX 1070, RX Vega 56, Arc A580 (6 GB) | GTX 1060, RX 580 (6 GB) |
| Minimum CPU | Ryzen 7 3700X | Ryzen 7 2700X / Core i5-11400F |
| 1080p 60 | high; RTX 5060 / RX 6800 XT; 12 GB; Ryzen 9 7900X | medium; RTX 2060 Super / RX 5700 / GTX 1070 Ti / Arc A750; 8 GB; Ryzen 7 5700X |
| 1440p 60 high | RTX 4070 Ti / RX 7800 XT | RTX 4060 / RX 7600 XT / Arc B580; 8 GB; Ryzen 7 5700X |
| 1440p 60 ultra | RTX 4080 | tier removed |
| 4K 60 ultra | RTX 5090 | RTX 4070 Ti / RX 9070; 12 GB; Ryzen 7 7800X3D |
| Oddities | 5060 with 12 GB; mismatched pairings | none spoken |

- Video 209 also names a Core i5-13600 next to the 7900X and a Core i7-8700K next to the 3700X on the April chart; those Intel parts are not spoken here.

## Creator's conclusions

- A 5090 for native 4K 60 max is not unheard of in foliage-heavy UE5 games; he credits the honesty of a native chart but does not call it optimized. It sits on the demanding side of UE5 releases.
- The GPU list must contain a typo; he cannot tell which entry is wrong.
- UE5 at 1080p high has worked fine on 8 GB in every UE5 game he tested; ultra/max sometimes has issues. He doubts the 12 GB figure.
- The CPU asks look far too high; hopefully a typo, otherwise the game is brutal on the CPU.
- Graphics look "UE5-ish": some scenes nice; character work, lip sync and dithered hair not impressive.

## Relevance to the build

- Superseded by the August chart (video 209), which cut every tier by adding Balanced upscaling and lowering the CPUs. Use video 209 for the build; this note records how far the first chart was off.
- **RX 9060 XT 16GB:** about RTX 5060 Ti 16GB class (general knowledge), the card Owen reads as the likely intended 1080p 60 high native pick; 16 GB clears the 12 GB ask.
- **RX 9070 GRE / 9070:** the April chart put 1440p 60 high native at RTX 4070 Ti / RX 7800 XT, and Owen names the RX 9070 as the AMD match for a 4070 Ti, so about 60 FPS at 1440p high native was the April expectation for that tier (inference).
- **CPU:** the April 7900X ask for 1080p 60 would have exceeded a Ryzen 5 7600 (general knowledge); the August chart dropped it to a 5700X. No launch benchmark yet.
