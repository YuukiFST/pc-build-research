# 204 · Daniel Owen: Control Resonant on older PCs (Ryzen 5 5600X with RTX 3060, GTX 1070, RX 6700 XT)

- **Channel:** Daniel Owen
- **Title:** Control Resonant on Older PCs
- **URL:** https://www.youtube.com/watch?v=SNKNJMuJ5ac
- **Date:** 2026-09-23 (26 min)
- **Transcript:** `sources/transcripts/20260923_control-resonant-on-older-pcs_SNKNJMuJ5ac/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; FPS are read loosely off the on-screen overlay during a run down a path into combat, not a fixed benchmark.
- **Sponsor:** none spoken.
- Follow-up to video 205 (current GPUs), adding older hardware and combat. Same game: requirements in video 201 (and video 227), RX 9070 XT vs RTX 5070 Ti in video 199.

## Test setup

- CPU: Ryzen 5 5600X on every run. GPUs: RTX 3060 12GB, GTX 1070 (the official minimum), RX 6700 XT (the official recommended AMD card).
- Post-processing (motion blur and others) turned off by hand. RT off unless noted (unavailable on the GTX 1070).
- Defaults the game chose at 1440p: High preset, RT off, Balanced upscaling on both the RTX 3060 (legacy CNN DLSS) and the RX 6700 XT (FSR 3, since FSR 4 is not official on RDNA 2). The GTX 1070 runs FSR 3, about 3.1 per the creator.
- Combat was not clearly heavier than running around the open world; performance varies a lot with location, fog and on-screen effects.

## Results

| GPU (Ryzen 5 5600X) | Output, preset | Upscaling | FPS spoken | 1% low | Limit |
|---|---|---|---|---|---|
| RTX 3060 12GB | 1440p High | DLSS Balanced, legacy CNN (default) | 66; 62 average after combat | upper 30s; uneven frame-time graph | mostly GPU (99%), some threads in the upper 80% range |
| RTX 3060 12GB | 1440p High | DLSS Balanced, DLSS 4.5 transformer | 48 (from 66) | not spoken | GPU |
| RTX 3060 12GB | 1080p High | Native | ~50 | not spoken | GPU |
| RTX 3060 12GB | 1080p High | DLSS Quality, legacy | mid-70s, 70s | not spoken | GPU |
| RTX 3060 12GB | 1080p High | DLSS Quality, DLSS 4.5 | close to 60, a bit under | not spoken | GPU |
| RTX 3060 12GB | 1080p Low | DLSS Quality, legacy | not spoken | not spoken | **CPU: GPU use as low as 60%, ~78%** |
| RTX 3060 12GB | 1080p Low | Native | mid-50s in combat | not spoken | GPU |
| RTX 3060 12GB | 1440p Low | Native | in the 40s | not spoken | GPU |
| RTX 3060 12GB | 1440p Low | DLSS Quality | in the 60s, held in combat | not spoken | GPU |
| RTX 3060 12GB | 1440p Low | DLSS Balanced | ~70 | not spoken | mixed: GPU use drops into the 80s |
| GTX 1070 | 1080p Low | Native (FSR) | ~30, also in combat | not spoken | GPU |
| GTX 1070 | 1080p Low | FSR Quality | mid-40s | not spoken | GPU |
| GTX 1070 | 1080p Handheld | FSR Quality | not spoken; 60 "probably off the table" | not spoken | GPU |
| GTX 1070 | 1080p Handheld | FSR Performance (540p internal) | mid-50s | not spoken | GPU |
| GTX 1070 | 1080p Handheld | Native | mid-30s; ~30 | not spoken | GPU |
| RX 6700 XT | 1440p High | FSR Balanced (default) | ~70 | not spoken | mostly GPU; brief drops, once 91% |
| RX 6700 XT | 1440p High | FSR Quality | 60-ish, dips below 60 in an explosion | not spoken | GPU use dropped with the FPS |
| RX 6700 XT | 1440p High | Native | ~40 | not spoken | GPU |
| RX 6700 XT | 1080p High | Native | a little under 60; mid-50s in combat | not spoken | occasional CPU dips |
| RX 6700 XT | 1080p High | FSR Quality | "pretty significantly" higher, not spoken | not spoken | not stated |
| RX 6700 XT | 1080p Medium | Native | 60-ish, close to a lock | not spoken | GPU, occasional CPU dips |
| RX 6700 XT | 1080p Low | Native | still 60-ish | not spoken | occasional CPU dips |
| RX 6700 XT | 1440p Low | Native | in the 40s | not spoken | GPU |
| RX 6700 XT | 1440p Low | FSR Quality | upper 60s to low 70s | not spoken | not stated |

- VRAM use: not spoken.
- The Handheld preset gains only a little over Low on both the GTX 1070 and RX 6700 XT.
- A capture-card glitch (blue, then black screen) on the RX 6700 XT run was not a GPU fault.

## Creator's conclusions

- The legacy DLSS default on the RTX 3060 is the right call for RTX 30 cards: DLSS 4.5 costs much more performance (66 to 48 FPS). The trade-off is weaker image quality, such as chain-link fences and fences behind green fog.
- Low still captures the look of the game (close to PS5, by his estimate), with more pop-in and blockier shadows.
- A Ryzen 5 5600X can struggle to stay much above 60 FPS; this class of hardware suits 60-ish FPS, and the CPU limits higher frame rates.
- At 1440p, the RTX 3060 and RX 6700 XT need upscaling. He dislikes FSR 3 below Quality and at 1080p.
- GTX 1070: playable at 1080p with FSR Quality (mid-40s) on a controller; upscaling, not the preset, ruins image quality.
- Personal view: the open-world structure ("activate some sensor towers") does not grab him; he prefers Remedy's linear games.

## Relevance to the build

- **CPU:** with a Ryzen 5 5600X the CPU becomes the limit around 60-70 FPS at Low with upscaling (GPU use down to 60%). For the AM4 budget build with a Ryzen 5 5600 (slightly slower than the 5600X, general knowledge), expect ~60-70 FPS caps in this game regardless of GPU. The Ryzen 5 7600 pick is untested here; video 199 used a 9800X3D to reach 170-190 FPS.
- Raster sits above the official recommended tier at 1080p: the RX 6700 XT gets ~60 at native 1080p Medium/Low. RX 9060 XT and RX 9070 GRE land above that (inference; video 205 measures the 9060 XT).
- No change to the GPU picks; this video argues against an AM4 5600 build for high refresh rates in this game.
