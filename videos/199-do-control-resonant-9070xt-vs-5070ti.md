# 199 · Daniel Owen: Control Resonant, RX 9070 XT vs RTX 5070 Ti at every preset

- **Channel:** Daniel Owen
- **Title:** RX 9070 XT vs RTX 5070 Ti in Control Resonant- Every Graphics Preset Tested, Native and FSR/DLSS
- **URL:** https://www.youtube.com/watch?v=HUKUGrmpvgE
- **Date:** 2026-09-24, launch day (16 min)
- **Transcript:** `sources/transcripts/20260924_rx-9070-xt-vs-rtx-5070-ti-in-control-resonant-ever_HUKUGrmpvgE/`
- **Captions:** auto-generated (`en-orig`). The captions mangle both card names: the RTX 5070 Ti is captioned "5700 XT", "5700 Ti" or "570 Ti", the RX 9070 XT "970XT" or "9700 XT"; the game is once captioned "Control Remastered". The context (RT Ultra exclusive to the Nvidia card, FSR 4 vs DLSS 4.5) makes the mapping unambiguous.
- **Sponsor:** none spoken.
- Same game: requirements in video 201 (and video 227), first performance test in video 205, older PCs in video 204.

## Test setup

- 1440p output, every preset, native and Balanced upscaling. Average FPS from a repeatable run that passes through combat without fighting.
- CPU: Ryzen 7 9800X3D. Memory and drivers not spoken.
- The game always runs FSR or DLSS, even at native (no TAA option), so native is FSR 4 vs DLSS 4.5 anti-aliasing, not identical images.
- **RT Ultra (path tracing) is Nvidia only**: it needs RTX Mega Geometry and Ray Reconstruction. On AMD the highest RT preset is High; every RT setting can then be raised to Ultra by hand except the ultra ray-traced transparencies, which stay at High. AMD has no Ray Regeneration in this game and uses an unspecified denoiser.
- Presets: Ultra, High, Medium, Low, and Handheld (the true lowest).

## Results (1440p, average FPS)

### Ray tracing on (non-RT settings at Ultra)

| Settings | Upscaling | RTX 5070 Ti | RX 9070 XT | Lead |
|---|---|---|---|---|
| Each card's maximum (5070 Ti RT Ultra + RR + Mega Geometry; 9070 XT RT High raised by hand, transparencies High) | Balanced | ~75 | mid-to-upper 40s | not like-for-like |
| AMD maximum on both (5070 Ti ultra transparencies and Ray Reconstruction off) | Balanced | 66 | 48 | 5070 Ti +38% |
| AMD maximum | Performance (9070 XT only) | not tested | ~60 | creator rejects it: chain-link fences break up |
| AMD maximum | Native | 31 | 21 | 5070 Ti +48% |
| RT High | Native | 48 | 31 | 5070 Ti +55% |
| RT High | Balanced | 89 | 64 | 5070 Ti +39% |
| RT Medium | Native | 55 | 44 | 5070 Ti +25% |
| RT Medium | Balanced | 96 | 81 | 5070 Ti +19% |
| RT Low | Native | 58 | 55 | 5070 Ti +5% |
| RT Low | Balanced | 102 | 94 | 5070 Ti +9% |

### Ray tracing off

| Preset | Upscaling | RX 9070 XT | RTX 5070 Ti | Lead |
|---|---|---|---|---|
| Ultra | Native | 84 | 75 | 9070 XT +12% |
| Ultra | Balanced | 124 | 126 | 5070 Ti +2% (tie) |
| High | Native | 100 | 87 | 9070 XT +15% |
| High | Balanced | 152 | 153 | 5070 Ti +1% (tie, under 1% rounded up) |
| Medium | Native | 117 | 96 | 9070 XT +22% |
| Medium | Balanced | 173 | 171 | 9070 XT +1% (tie) |
| Low | Native | 119 | 97 | 9070 XT +23% |
| Low | Balanced | 174 | 171 | 9070 XT +2% (tie) |
| Handheld | Native | 137 | 109 | captions cut the spoken percentage (137/109 is +26%, computed here) |
| Handheld | Balanced | 187 | 180 | 9070 XT +4% |

- Low and Medium give nearly the same FPS at native.
- 1% lows: shown on screen, not spoken.
- VRAM use: not spoken.

## Creator's conclusions

- RT off at native: the 9070 XT is clearly faster, and the lower the preset, the bigger the lead. With upscaling it becomes a tie.
- RT on: the 5070 Ti leads, more as RT settings rise. The game looks Nvidia-sponsored on the RT side.
- RT Ultra with Balanced upscaling at 1440p is usable on the 5070 Ti; the 9070 XT's maximum RT is not usable even with upscaling, except at FSR Performance (~60 FPS), which costs too much image quality.
- Sensible AMD settings: RT High with FSR Balanced (64 FPS, "felt pretty playable" on a controller), or RT Medium with FSR Balanced (81 FPS).
- Scalability: Handheld with Balanced upscaling nears 200 FPS, which needs a CPU that keeps up. Even Handheld at native gives only a little over 100 FPS on the 5070 Ti, so lower-end hardware has to rely on upscaling. He calls the game heavy but not unoptimized.

## Relevance to the build

- **RX 9070 XT at 1440p:** 84 FPS native Ultra without RT, 124 with FSR Balanced; with RT Medium plus FSR Balanced, 81. The 9070 XT pick holds for raster, and RT High/Medium is playable with upscaling.
- **RTX 5070 Ti premium (~48% more in Brazil):** buys nothing with RT off (tie with upscaling, behind at native) and 19-39% at RT Medium/High plus path tracing access. Only for a buyer who wants path tracing here.
- The 9070 GRE and 9060 XT tiers are not tested here; see video 205 for the 9060 XT and RTX 5060 Ti.
- The ~170-190 FPS upscaled figures were reached with a 9800X3D. Video 204 shows a Ryzen 5 5600X limiting FPS near 60-70, so a Ryzen 5 7600 should be checked against these frame rates (inference: no 7600 test exists for this game).
