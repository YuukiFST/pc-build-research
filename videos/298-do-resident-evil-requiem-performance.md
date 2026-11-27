# 298 · Daniel Owen: Resident Evil Requiem PC performance

- **Channel:** Daniel Owen
- **Title:** Resident Evil Requiem PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=dbvzwB6f86E
- **Date:** 2026-02-27 (42 min), launch build of the game
- **Transcript:** `sources/transcripts/20260227_resident-evil-requiem-pc-performance-tested_dbvzwB6f86E/`
- **Captions:** auto-generated (`en-orig`). The RTX 5060 Ti is once captioned "560 Ti". Only spoken numbers appear; they are read off the live counter during play, so treat them as about ±5 FPS (inference).
- **Sponsor:** Jawa.gg (code Owen10, US$ 10 off; skipped).
- Related: video 219 (RTX 5070 vs 5070 Ti, Requiem at max + RT High and path tracing), video 220 (RX 9060 XT 16GB vs RTX 5060 Ti 16GB vs RX 9070 GRE), video 225 (GRE vs RX 9070 vs RX 9070 XT), video 231 (8GB VRAM in 2026), video 232 (RTX 5070 vs RX 9070).

## Test setup

- **Low-end PC:** RTX 3060 12GB, Ryzen 5 5600, 32 GB RAM. The official recommended spec is an RTX 2060 Super 8GB or RX 6600 with a Ryzen 5 5500.
- **High-end PC** for the RTX 5060 Ti 8GB, RTX 5070, RX 9070 and RTX 5090; its CPU is not named in this video ("the CPU is not going to be a limiting factor").
- One city street with many NPCs and moving cars, played live; no fixed benchmark run.
- 1440p display; frame generation turned off for every test (the game switches it on by itself in some presets).
- Presets: Normal, High, Max; ray tracing Normal / High; path tracing (Nvidia only at launch). Upscaling labelled per row; "native" is the game's TAA, or DLAA / FSR 4 native AA where stated.
- Denuvo allows five hardware changes per 24 hours, which capped the card list.
- **Cards in play:** the RX 9070 is tested. The RX 9060 XT 16GB, RX 9070 GRE 12GB, RX 9070 XT and RTX 5060 Ti 16GB are absent; the RTX 5060 Ti is the 8GB model.

## Results for the build's cards and the VRAM-limit cards

| Card | Resolution | Settings | Rendering | FPS | Notes |
|---|---|---|---|---|---|
| RX 9070 16GB | 1440p | Max, RT off | Native TAA | not spoken ("nice and high", a bit above the RTX 5070's over 100) | No issues |
| RX 9070 16GB | 1440p | Max, RT off | FSR 4 Quality (upscaled) | 160+ | |
| RX 9070 16GB | 1440p | Max + RT Normal | FSR 4 Quality (upscaled) | over 100 | RT reflections grainy |
| RX 9070 16GB | 1440p | Max + RT Normal | Native | about 90, into the 80s in motion | |
| RX 9070 16GB | 1440p | Max + RT High | Native | over 60 ("around 60 or so" when recalled later) | Highest RT allowed on AMD |
| RX 9070 16GB | 1440p | Max + RT High | FSR 4 Quality (upscaled) | about 100 | |
| RTX 5070 12GB | 1440p | Normal | Native | well over 100 | No stutter after a GPU swap |
| RTX 5070 12GB | 1440p | Max, RT off | Native TAA | over 100 | "a lot of headroom" |
| RTX 5070 12GB | 1440p | Max + RT Normal | Native | about 80, mid-70s | No VRAM warning |
| RTX 5070 12GB | 1440p | Max + RT Normal | DLSS Quality (upscaled) | not spoken | **10.5 GB VRAM** shown; one stutter on turning |
| RTX 5070 12GB | 1440p | Max + RT High | DLSS Quality (upscaled) | 80s-90s | **Game VRAM warning**; stutters "could be in store" |
| RTX 5070 12GB | 1440p | Max + path tracing | DLSS Performance (720p internal, upscaled) | 60-70, dips to the mid-50s | VRAM warning stays; the game resets DLSS to Performance on restart |
| RTX 5070 12GB | 1440p | Max + path tracing | DLSS Balanced (upscaled) | about 50, 40s-50s | |
| RTX 5070 12GB | 1440p | Max + path tracing | DLSS Quality (upscaled) | lower 40s | |
| RTX 5060 Ti 8GB | 1080p | Max, RT off | Native TAA | mid-80s, then **big stuttering** | Red VRAM warning in the menu; the RTX 3060 12GB ran the same scene clean |
| RTX 5060 Ti 8GB | 1080p | Auto-configured: Normal, resolution scale max | Native | "a lot higher" (not spoken) | Stutters gone in the same spot |
| RTX 5060 Ti 8GB | 1440p | Normal | Native TAA | about 100 | Smooth frame-time graph; no stutter on the camera cut |

## Other cards

| Card | Resolution | Settings | Rendering | FPS | Notes |
|---|---|---|---|---|---|
| RTX 3060 12GB + Ryzen 5 5600 | 1440p | Auto-configured "performance": Normal, RT off, hair strands on | DLSS Performance (720p internal, upscaled) | cutscenes nearly 100, then 90s; gameplay 76, city over 80; interiors over 100 | Mostly GPU-bound; a cutscene drops near 60 with 1% lows over 50; DLSS preset K. Auto-configure for quality failed at 1440p |
| RTX 3060 12GB + Ryzen 5 5600 | 1440p | Normal + RT Normal | DLSS Performance (upscaled) | close to 60 | Puddle reflections break up |
| RTX 3060 12GB + Ryzen 5 5600 | 1440p | Normal + RT Normal | DLAA (native) | about 30 | |
| RTX 3060 12GB + Ryzen 5 5600 | 1440p | Normal + RT Normal | DLSS Balanced (upscaled) | mid-50s | |
| RTX 3060 12GB + Ryzen 5 5600 | 1440p | Normal + path tracing | DLSS Performance (upscaled) | well short of 30 | |
| RTX 3060 12GB + Ryzen 5 5600 | 1080p | Normal + path tracing | DLSS Performance (upscaled) | about 30 | |
| RTX 3060 12GB + Ryzen 5 5600 | 1080p | Max, RT off | Native TAA | over 60; cutscenes in the 50s | |
| RTX 5090 | 1440p | Max + RT High | Native | about 130, over 120 | |
| RTX 5090 | 1440p | Max + RT High | DLSS Quality (upscaled) | about 170 | |
| RTX 5090 | 4K | Max + RT High | DLSS Quality (upscaled) | a little over 100 | |
| RTX 5090 | 4K | Max + RT High | Native | over 60 | |
| RTX 5090 | 4K | Max + path tracing | DLSS Performance (upscaled) | over 60 | |
| RTX 5090 | 4K | Max + path tracing | DLSS Balanced (upscaled) | just below 60 | |
| RTX 5090 | 4K | Max + path tracing | DLSS Quality (upscaled) | 40s | |
| RTX 5090 | 4K | Max + path tracing | DLAA (native) | 25 | Path tracing requires DLSS; no TAA |
| RTX 5090 | 1440p | Max + path tracing | DLAA (native) | about 50 | |
| RTX 5090 | 1440p | Max + path tracing | DLSS Quality (upscaled) | mid-80s | |

- Daniel Owen: with a base of about 50 FPS, 2x frame generation would still feel acceptable to some players (not measured).

## Prices (US, February 2026)

| Item | Price |
|---|---|
| RTX 5060, lowest new | US$ 340 |
| RTX 3060 Ti on Jawa.gg (used) | US$ 225 |
| RTX 5090 | "closer to US$ 4,000" (US$ 2,000 before) |
| RX 9070 vs RTX 5070 | "pretty much exactly the same price" new |
| RTX 5060 Ti 16GB | "incredibly expensive now with the RAM shortage" (no figure) |

## Creator's conclusions

- The game is "really scalable": Normal settings look great and run very well; RT Normal and High are not extreme; path tracing is very heavy.
- VRAM is the concern: 8GB cards need lower settings (textures first), and 12GB cards need care with heavy RT and path tracing.
- The RX 9070 has "a lot of headroom" at 1440p max + RT High, but no path tracing on AMD at launch.

## Relevance to the build

- **Answers in part "which setting clears the 12GB limit" for Resident Evil Requiem:** on the 12GB RTX 5070 at 1440p, max + RT Normal stays below the game's VRAM warning (10.5 GB shown with DLSS Quality), and RT High triggers it. With video 225 (the 12GB GRE falls short at max + RT High native, fine at Normal without RT) this points to **max + RT Normal** as the 12GB ceiling at 1440p. That is one short scene on Nvidia; the GRE is not tested (inference). Bears on `games-2026.md` ("12GB falls short at 1440p max settings with RT ... the GRE needs the high preset or lower textures there").
- **RX 9070 at native 1440p:** about 90 at max + RT Normal and over 60 at max + RT High, against 65 for max + RT High in Daniel Owen's later fixed run (video 225). The two agree within the ±5 FPS reading error (inference). Bears on `games-2026.md` table rows for Requiem.
- **1080p native:** only the RTX 3060 (over 60 at max, RT off) and the RTX 5060 Ti 8GB (VRAM stutter at max) are tested; the build's cards have no 1080p figure here, so that open item stays open for this game.
- **8GB:** the RTX 5060 Ti 8GB stutters at 1080p max without RT where the RTX 3060 12GB does not, supporting `gpu.md`'s rejection of the RX 9060 XT 8GB (inference: the 9060 XT 8GB itself is not tested).
- Launch build (February 2026) and a live run; videos 219, 220 and 225 (June-July 2026) supersede it for figures.
