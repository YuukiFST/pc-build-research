# 251 · Hardware Accent: The problem with VRR nobody talks about

- **Channel:** Hardware Accent
- **Title:** The Problem With VRR Nobody Talks About
- **URL:** https://www.youtube.com/watch?v=P61t2kQVkj4
- **Date:** 2026-08-12 (24 min)
- **Transcript:** `sources/transcripts/20260812_the-problem-with-vrr-nobody-talks-about_P61t2kQVkj4/`, YouTube's automatic captions, first pasted by the user from the transcript panel on 2026-11-27 (the download script hit HTTP 429), then read with the panel script (`scripts/yt_panel_transcript.py`) on 2026-11-27; the script's text matches the paste and adds only the end-screen cues.
- **Note on the pasted text:** the panel's first chapter is titled "Understanding VRR flicker"; the length matches this video (24:22 on YouTube, the text ends at 24:16), not video 244 (17:16). The panel script, run on this video ID, returns the same text, which confirms the attribution.
- **Captions:** automatic. "VR" means VRR throughout; "VI panels" are VA panels; "art.com" is likely rtings.com (unconfirmed); "RTS Skyline" is RTSS Scanline Sync.
- Related notes: video 244 (the same LFC test two months later), 245, 249.

## Test setup

| Item | Value |
|---|---|
| Display | 4K 120 Hz TV, VRR range 48-120 Hz ("probably the most common range") |
| Other screens owned | a 144 Hz TV with a 240 Hz mode; a 1080p 75 Hz VRR monitor |
| Tools | Special K's FPS and refresh overlay (shown against RTSS) |
| Game | not named |
| Viewers' clips | refresh readouts filmed on their monitors |

## Why VRR flickers or feels worse

- Flicker is common, worse on OLED, and also on VA panels; the consensus is high contrast plus big refresh swings.
- Even at a perfect FPS the refresh rate may not be perfect: a viewer's 64 FPS clip jumped "over 100" Hz.
- The same swings may make VRR feel less smooth than a fixed refresh, especially on 300 Hz+ monitors.
- A review site's flicker tests showed different monitors with very different levels; a VA monitor was the worst, so contrast is "maybe half of the story".
- A monitor listed with a G-Sync range of 10-120 Hz does not actually run at 20 Hz.

## Viewers' clips (RTSS limiters)

| Case | Refresh readout |
|---|---|
| RTSS Async, 100 FPS | "crazy unstable" |
| RTSS Async with frame generation, 58 FPS base on 120 Hz (116 output) | between 68 and 119 Hz |
| RTSS Front Edge Sync, same case | about 1 Hz, with brief swings |

## LFC on his 48-120 Hz screen

| FPS | Refresh | Note |
|---|---|---|
| 100 | 100 Hz | expected |
| 45 | 90 Hz | outside the range, LFC doubles |
| 30 | 60 Hz, then 90 Hz by itself | coming from 45 it usually gives 60 |
| 10 | 80 Hz (8x) | — |
| 20 | 80 Hz (4x); the captions also give 3x for another case | "not always double" |
| 50 | 100 Hz | **inside** the range |
| 52 | 104 Hz, "becoming unstable" | — |
| 54 | very unstable | — |
| 55 | 110 Hz | 5 FPS from 60 |
| 60 | 60 Hz | — |

He calls this the biggest misconception about VRR: a dip of 5 FPS under 60 for 1% of the time is enough to trip LFC.

## Solutions he lists

| Option | His result |
|---|---|
| VRR off | many people prefer it; not necessarily the fix |
| A stable limiter with VRR on (RTSS Front Edge Sync, Special K) | his choice: VRR better for him at 60 FPS and even at 30 |
| Half V-Sync (Nvidia Inspector: 1/2, 1/3, 1/4 refresh) | heavy latency; works for some |
| RTSS Scanline Sync, half refresh (VRR off) | did not work on his monitor; works for others |
| Special K: Normal, Low Latency (VRR-optimized) and Latent Sync limiters | Latent Sync's options resemble half V-Sync at "way lower" latency; better for him combined with FreeSync |
| Linux, MangoHud early limiter | his personal favourite |
| VRR off on 300 Hz+ monitors | for 60 FPS, 300 Hz is an exact 5x; people with fast monitors often prefer VRR off (hearsay; he owns none) |
| AMD FRTC | very heavy, about the latency of triple-buffered V-Sync |
| Radeon Chill, both values equal | much lighter, "excellent"; without VRR set it to an integer fraction of refresh (50 or 100 on 100 Hz) |
| Lower the maximum refresh slightly (144 to 120 Hz) | some monitors, even overclocked ones, behave worse at their maximum |

- Third-party limiters can count as modding or cheating in online games.
- His 75 Hz 1080p monitor, with its narrow range, never doubles and makes 60 FPS feel "fantastic": cheaper gear can behave better.
- RTSS settings shown: frame-presentation calculation point, Front Edge Sync, percentile buffer "unlimited" (manual reset) or "ring" (auto-reset every 5-10 s).

## Relevance to the build

- Monitor: an FPS target at or above about 60 on a 48 Hz floor avoids the LFC doubling seen at 50-55 FPS. A wide range (48-280 Hz on the MO27Q28G, video 302) does not prevent it.
- Flicker risk is highest on OLED and VA; it agrees with video 305 (OLED VRR flicker unsolved) and video 304 (the AOC VA shows flicker at high frame-rate swings).
- Settings: a stable limiter (RTSS Front Edge Sync) keeps the refresh within about 1 Hz where Async swings 68-119 Hz; see [display-and-settings.md](../analysis/display-and-settings.md).
