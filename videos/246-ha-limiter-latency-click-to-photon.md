# 246 · Hardware Accent: Should you limit your FPS? Real latency testing

- **Channel:** Hardware Accent
- **Title:** Should You Limit Your FPS? Real Latency Testing
- **URL:** https://www.youtube.com/watch?v=yyvq7Oc6uhQ
- **Date:** 2026-09-27 (19 min)
- **Transcript:** `sources/transcripts/20260927_should-you-limit-your-fps-real-latency-testing_yyvq7Oc6uhQ/`, YouTube's automatic captions, first pasted by the user from the transcript panel on 2026-11-27 (the download script hit HTTP 429), then read with the panel script (`scripts/yt_panel_transcript.py`) on 2026-11-27; the script's text matches the paste and adds only the end-screen cues.
- **Captions:** automatic. "Intel present mode" is PresentMon; "PCL" is FrameView's PC latency; "front edge"/"front end sync" are RTSS Front Edge Sync; "back end sync" is Back Edge Sync.
- The latency bars are on screen; only spoken values are recorded. The device is described as an LDAT-style click-to-photon sensor; its brand is not spoken. Related notes: videos 256 (OSRTT limiter latency), 247, 248.

## Test setup

| Item | Value |
|---|---|
| Competitive game | Counter-Strike 2, 4:3 stretched, below 1080p; workshop map "CS2 latency test" (an empty room with one white window for the sensor); the game caps at 1,000 FPS |
| Single-player game | Cyberpunk 2077, 120 FPS cap |
| Display | TV, 4K 144 Hz with VRR; 1080p 240 Hz mode without VRR |
| Tools | RTSS (through Afterburner), Nvidia FrameView (PC latency, based on PresentMon), click-to-photon sensor |
| Recording | full-desktop capture costs "very heavy" performance, so FPS on camera is lower than off camera |
| Runs | each setting a few times; the best run is shown; spread up to about 3 ms (12 to 15 ms) |
| GPU | Radeon (the video mentions AMD FRTC and Chill on his PC); model not spoken |

## Counter-Strike 2

| Setting | Spoken result |
|---|---|
| Uncapped, about 700+ FPS | PC latency a little over 4.5 ms |
| RTSS Front Edge Sync at 700 | PC latency "very often below four"; 1% low and 0.1% low higher |
| Latency map, about 900 FPS, capped 950 then 800 | "doesn't matter much" |
| 144 Hz TV, capped 138 FPS, in-game limiter | best; 6 ms PC latency; every other limiter adds "quite a lot" |
| V-Sync (internal only) | 14.5 ms PC latency |
| Best case PC latency vs click to photon | under 2 ms PC latency vs almost 12 ms click to photon; some runs up to 15 ms |
| In-game limiter, click to photon | quickest, 17.12 ms (at the low FPS of the 144 Hz test) |
| V-Sync at 240 Hz | better than V-Sync at 144 Hz (more FPS) |
| Same FPS cap (120 or 138) at 240 Hz vs 144 Hz | 240 Hz **slower** on this TV; he blames pixels too slow for 240 Hz |

## Cyberpunk 2077, 120 FPS, click to photon

| Limiter | Spoken result |
|---|---|
| In-game | about the same as RTSS Async and Back Edge Sync |
| RTSS Front Edge Sync | about 3 ms more, "basically irrelevant" in single-player |
| Radeon Chill | about identical to in-game |
| AMD FRTC | higher |
| Framepacer 0.5 (early access) | the same as Front Edge Sync |
| Special K | 25 ms average over three runs; he suspects his own measurement error |
| 144 Hz vs 140 Hz modes | the captions say 144 Hz gave better click to photon than "140 Hz"; the second number may be a caption cut (240 Hz fits the context) |

- A limiter can lower latency: at 100% GPU utilization there is a latency penalty, and capping below the GPU limit gives it "room to breathe". At a cap far below the limit the limiters add latency; near 100% the order "would be closer together or even reverted".

## VRR stability by limiter

| Case | Refresh readout |
|---|---|
| A viewer's screen | between 60 and 300 Hz, "a world record of most unstable VRR" |
| CS2, in-game limiter at 120 on 144 Hz | unstable, occasionally over 140 Hz |
| CS2, Front Edge Sync | less than 1 FPS of instability |
| Cyberpunk, AMD FRTC | the most stable, less than 1 FPS |
| Cyberpunk, in-game limiter | "very, very good" but below FRTC |
| Linux, MangoHud early limiter | very stable VRR; latency not measurable on Linux |

## Frame time against FPS

| FPS | Point |
|---|---|
| 30 vs 60 | "massive difference" |
| 120 vs 240 | half the frame time but only 4 ms |
| 60 vs 120 or 144 Hz | "huge" |
| 500 Hz | small gain for a lot of money |

## Creator's conclusions

- Competitive games: the in-game limiter, lowest latency; at 500-900 FPS smoothness takes care of itself.
- Single-player: his favourite is RTSS Front Edge Sync; on Linux, MangoHud's early limiter.
- PC latency alone exaggerates the gaps between limiters: the monitor adds most of the total.
- Do not run third-party tools in competitive online games (ban risk).

## Relevance to the build

- Latency numbers add to video 256 in [display-and-settings.md](../analysis/display-and-settings.md): Front Edge Sync about +3 ms click to photon at 120 FPS in Cyberpunk, Chill and Async about equal to the in-game limiter, FRTC higher.
- Monitor: a mode's top refresh rate can be slower than a lower one if the panel is slow (his TV at 240 Hz). Monitor reviews with measured response times (videos 302-304) cover this for the candidates.
- Disagreement: Special K measured 25 ms here (he doubts the result); in video 256 its low-latency mode was near RTSS Async.
