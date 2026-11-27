# 03 · 5800X3D vs 9800X3D with GPU data overlaid

- **Channel:** Hardware Unboxed (Steve)
- **Title:** 5800X3D vs. 9800X3D, The "Real-World" Gaming Difference Benchmarked
- **URL:** https://www.youtube.com/watch?v=PGd7VKud2h0
- **Date:** 2026-11-17
- **Transcript:** `sources/transcripts/20261117_5800x3d-vs-9800x3d-the-real-world-gaming-difference_PGd7VKud2h0/`, YouTube's automatic captions, first pasted by the user from the transcript panel on 2026-11-27 (the download script hit HTTP 429), then read with the panel script (`scripts/yt_panel_transcript.py`) on 2026-11-27; the script's text matches the paste and adds only the end-screen cues.
  The note was first written from an earlier paste; the panel text adds the numbers marked below.
- **Sponsor:** Sapphire (Nitro+ Radeon 9000 and X870 boards; not recorded).

## Test setup

- CPU: 1080p, RTX 5090, medium and ultra presets.
- GPU: RTX 5090, RTX 5080, RX 9070 XT and RX 9060 XT on a 9800X3D at 1080p, 1440p and 4K.
- The new chart overlays each GPU's **1% lows** on the CPU chart.
- Why 1080p and not 720p: at 720p some games lost frame rate on the RTX 5090, which HUB puts down to too little pixel work to use all its cores.

## Historical evidence on the method

| Year | Test | Result |
|---|---|---|
| 2022 | RTX 3090 Ti, native 1080p (Watch Dogs Legion, SotTR, Horizon Zero Dawn) | 5800X3D 33% > 3950X |
| 2022 | Same test at 4K with balanced upscaling | All three CPUs tie |
| 2024 | RTX 4090, 1080p (Starfield, Space Marine 2, Jedi Survivor) | 5800X3D almost 50% > 3950X, and ahead at 4K with upscaling too |

Takeaway: more cores (3950X, 16 cores) did not buy gaming longevity. The 1080p test predicted the future correctly.

## Benchmarks

| Game | Key result |
|---|---|
| Starfield (launch review, 1080p ultra, RTX 4090) | 9800X3D 140 FPS vs 5800X3D 93 FPS; an RTX 4080 at 4K gives about 40 FPS, so the 4080 limits first, until settings are lowered for a 144 Hz target |
| Marvel Rivals | 9800X3D +47% (medium), 1% low +30%; +34% on ultra. The 5800X3D only limits the 5090 at 1080p ultra, and the 5090 and 5080 on medium. At 1440p it only limits the 5090, not the 5080 or 9070 XT. At native 4K, no GPU; the 5090 is under 100 FPS at 4K ultra. |
| Space Marine 2 | 9800X3D +45% avg, +51% 1% low. The 5800X3D limits the 5090, 5080 and 9070 XT. At 1080p medium it even limits the 9060 XT. **On ultra, 5800X3D + 9060 XT is a balanced pairing.** At 1440p it still limits the 9070 XT, 5080 and 5090 at any preset, while a 9060 XT becomes the bottleneck. At 4K it limits the 5090 on ultra and the 5080 and 5090 on medium; a 9070 XT or 9060 XT is fine. |
| AC Black Flag Resynced | Avg only +6% (medium) and +3% (ultra high), but **1% low +40% (medium) and +26% (ultra high)**. At 1080p medium the 5800X3D limits the 5090, 5080 and 9070 XT; at ultra high only the 5090. At native 1440p it only limits the 5090 on medium, and the 5080 loses a few FPS. 4K ultra high sits around 60 FPS. |

## 14-game average

| Source | 5800X3D (avg) | 9800X3D vs 5800X3D |
|---|---|---|
| 9800X3D launch review (RTX 4090, high presets) | 148 FPS | +39% |
| New dataset (RTX 5090, maxed presets) | 142 FPS | +33% (+35% on medium) |

## Cost per frame (9800X3D review)

- 9800X3D: US$480 MSRP, a **67% premium** per frame.
- Ryzen 5 7600X: **over 70% of the performance for well under half the price.**

## Creator's conclusions

- Upgrade the CPU only when it stops delivering the FPS you want.
- The 5800X3D still delivers over 100 FPS, averaging about 140, when the GPU keeps up.
- 1% lows reveal gaps the average hides.
- At launch the 5800X3D averaged over 140 FPS, "rubbing shoulders" with the Ryzen 7 7700X (the captions say "77y700X").
- Space Marine 2 hordes above 100 FPS need a 9800X3D; 90 FPS or less is fine on a 5800X3D.
- A CPU review is not a system review; the games are tools to measure the CPU.

## Relevance to the build

- A 9060 XT-class GPU does not need a top CPU. At 1440p the GPU limits first.
- The Ryzen 5 7600/7600X has the best cost per frame.
