# 233 · Daniel Owen: Subnautica 2 PC performance

- **Channel:** Daniel Owen
- **Title:** Subnautica 2 PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=pH6_C0PF5fE
- **Date:** 2026-05-16 (29 min), early-access build
- **Transcript:** `sources/transcripts/20260516_subnautica-2-pc-performance-tested_pH6_C0PF5fE/`
- **Captions:** auto-generated (`en-orig`). The RX 9060 XT is captioned "960 XT", the RX 9070 XT "970 XT", the RTX 5060 Ti once "560 Ti". Owen plays live in the opening area, so FPS are spoken as ranges, not benchmark averages. No VRAM figure is spoken.
- **Sponsor:** none spoken.
- Official system requirements: see video 237. Later fixed-run numbers for this game: videos 219, 223, 224, 225, 231, 232.

## Test setup

- Low-end platform: Ryzen 5 5600X with RTX 3060 12 GB, then GTX 1060 (VRAM size not spoken).
- High-end platform: Ryzen 7 9800X3D with RTX 5060 Ti 16 GB and RX 9070 XT.
- **RX 9060 XT on the 9800X3D would not launch**: the game crashed at start-up on the latest drivers, after a PC restart too; the 9070 XT on the same PC worked. Not troubleshot.
- Unreal Engine 5. Presets: Low, Medium, High, Epic. Owen restarts the game after each preset change.
- Default settings on both PCs: 1440p output, Medium preset, TSR with a 60 FPS frame-rate target (dynamic resolution). The TSR "quality" range is 50-75% per axis; the Performance floor is 50% per axis (25% of the pixels).
- Upscalers: DLSS (preset K shown on the RTX 3060, not the DLSS 4.5 presets L or M) and TSR. **No FSR of any version**, so no FSR 4 driver upgrade either; AMD cards use TSR. DLSS Balanced is about 58% per axis.
- Only the opening area was played; later areas may be heavier (Owen's caveat).

## Results (FPS, observed ranges)

| GPU (CPU) | Resolution | Preset | Upscaling | FPS | Notes |
|---|---|---|---|---|---|
| RTX 3060 12 GB (5600X) | 1440p | Medium | TSR, 60 FPS target (default) | around 60, dips slightly under | |
| RTX 3060 12 GB | 1440p | Medium | DLSS Balanced | lower than the TSR default | TSR was upscaling more aggressively |
| RTX 3060 12 GB | 1440p | Medium | DLSS Performance (720p internal) | mid 50s above water, over 60 underwater; about 80 looking at the sky | Back to the default's level, sharper than TSR |
| RTX 3060 12 GB | 1440p | Medium | DLSS Balanced (second try) | mid 50s, "60-ish" | Owen's choice for VRR |
| RTX 3060 12 GB | 1440p | Medium | DLSS Quality | mostly mid 50s | |
| RTX 3060 12 GB | 1080p | Medium | DLSS Quality | about 70 | |
| RTX 3060 12 GB | 1080p | Medium | DLAA (native) | about 60, dips into the 50s | |
| RTX 3060 12 GB | 1080p | Medium | Off (native, probably TSR anti-aliasing) | mid 50s, "a little under 60" | |
| RTX 3060 12 GB | 1080p | Low | Native | mostly over 60, "60-something" average; dips into the 50s | |
| RTX 3060 12 GB | 1080p | Low | DLSS Quality | "well over 60" | Not CPU-bound: GPU usage and power high, busiest 5600X cores upper 70s to 80s % |
| RTX 3060 12 GB | 1080p | Epic | DLSS Quality | mid 30s to about 40 | 30-40 FPS players only |
| RTX 3060 12 GB | 1080p | Epic | Native | "well under" 30 | Not playable |
| RTX 3060 12 GB | 1080p | High | DLSS Quality | dips under 60 above water, much better underwater | Owen's pick for this PC at 1080p |
| GTX 1060 (5600X) | 1080p | Low | Native | below 30 | No DLSS on GTX |
| GTX 1060 | 1080p | Low | TSR Quality (60 FPS target) | 40s-50s, mid 40s typical | |
| GTX 1060 | 1080p | Low | TSR Performance (540p) | little change, dips into the 40s | Cannot lock 60 at any setting |
| RTX 5060 Ti 16 GB (9800X3D) | 1440p | Medium | Native | 60-ish, dips into the 50s; better underwater | |
| RTX 5060 Ti 16 GB | 1440p | Medium | DLSS Balanced | well over 80, 90-ish; about 80 and upper 70s with more geometry | |
| RTX 5060 Ti 16 GB | 1440p | High | DLSS Balanced | "well over 60" | |
| RTX 5060 Ti 16 GB | 1440p | High | Native | 40s above water; upper 40s to low 50s underwater | |
| RTX 5060 Ti 16 GB | 1080p | High | Native | 70s | |
| RTX 5060 Ti 16 GB | 1080p | High | DLSS Quality | 90-100 | |
| RTX 5060 Ti 16 GB | 1080p | Epic | DLSS Quality | 60-ish; about 90 looking at the sky | |
| RTX 5060 Ti 16 GB | 1080p | Epic | Native | around 40 | |
| RTX 5060 Ti 16 GB | 1440p | Epic | Native | around 30, drops below | |
| RTX 5060 Ti 16 GB | 1440p | Epic | DLSS Balanced | 50-ish | |
| RX 9070 XT (9800X3D) | 1440p | Epic | Native | mid 40s | |
| RX 9070 XT | 1440p | Epic | TSR Quality (50-75%, 60 FPS target) | holds over 60 | Blurrier than FSR 4 would be |
| RX 9070 XT | 1440p | High | Native | upper 80s to the 90s | Owen would stay native here |
| RX 9070 XT | 1440p | High | TSR Quality | over 100 | |

## Creator's conclusions

- High is the sweet spot, as in most UE5 games: most of Epic's look at much better performance. Medium cuts major features. **Avoid Epic** unless the hardware is very powerful.
- An RTX 3060 class PC gets a reasonable experience at 1080p and 1440p with lower settings and upscaling; a GTX 1060 cannot reach 60 FPS.
- The 5060 Ti 16 GB "does fine" at High; the 9070 XT (about 5070 Ti class, he says) runs 1440p High native at 85-95 FPS.
- Complaints: no FSR at all (TSR only on AMD) and the 9060 XT crash. The game looks good and colourful; UE5 raised the cost over the first game.

## Relevance to the build

- **9060 XT / 5060 Ti 16 GB tier:** 1080p High native 70s, DLSS Quality 90-100; 1440p High needs upscaling (40s-50 native, "well over 60" DLSS Balanced); 1440p Medium native about 60. The 9060 XT itself was not measured (crash), so its numbers are inferred from the 5060 Ti; video 220 puts them within a few percent elsewhere.
- **9070 XT tier:** 1440p High native 85-95 FPS, Epic native mid 40s. The 9070 GRE was not tested (inference from videos 225 and 232: GRE about 15-25% below the XT in this game).
- **AMD caveat:** TSR is the only upscaler on Radeon, so AMD loses image quality, not FPS, when upscaling. One AMD card crashed at launch in this early-access build; check later patches before treating it as a lasting issue.
- **CPU:** the 5600X was not the limit at 1080p Low with DLSS Quality on a 3060. No CPU limit was seen on the 9800X3D in this video (video 225 shows one around 140-160 FPS at 1440p Medium upscaled).
- 40°C ambient: no temperatures or power spoken.
