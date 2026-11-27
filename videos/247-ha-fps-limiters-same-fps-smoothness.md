# 247 · Hardware Accent: Same FPS, different smoothness, FPS limiters tested

- **Channel:** Hardware Accent
- **Title:** Same FPS, Different Smoothness- FPS Limiters Tested
- **URL:** https://www.youtube.com/watch?v=GilGUPfVg8I
- **Date:** 2026-09-02 (39 min)
- **Transcript:** `sources/transcripts/20260902_same-fps-different-smoothness-fps-limiters-tested_GilGUPfVg8I/`, YouTube's automatic captions, first pasted by the user from the transcript panel on 2026-11-27 (the download script hit HTTP 429), then read with the panel script (`scripts/yt_panel_transcript.py`) on 2026-11-27; the script's text matches the paste and adds only the end-screen cues.
- **Captions:** automatic. "Intel present (mode/modemon)" is PresentMon; "Catuner"/"Viva tuner" RTSS; "front edge sync" RTSS Front Edge Sync; "back edge sync" Back Edge Sync; "antilock" reads as AMD Anti-Lag (inference); "11600" in "FPS display is 11600" reads as 116.00 FPS.
- He runs RTSS, PresentMon, FrameView, Special K and Framepacer together, knowing they are not meant to be combined; Special K crashed the game, PresentMon and FrameView at the end. Related notes: videos 248, 249, 256, 258, 260.

## Test setup

| Item | Value |
|---|---|
| Game | Cyberpunk 2077, 1080p, same camera spot |
| Target | 120 FPS for every limiter |
| GPU | Radeon (Nvidia Reflex does not run and falls back to Async); model not spoken |
| Tools | PresentMon overlay (1% low, FPS display, animation error, PC latency), Nvidia FrameView (1% low), Steam overlay, RTSS, CapFrameX beta |
| Background | OBS, a video player and a web browser open during the tests |
| Latency | PC latency only; the creator adds about 20 ms for mouse and monitor to estimate the total, "probably closer to 30 35 milliseconds" |

## Baseline

| Case | Spoken result |
|---|---|
| RTSS Async at 120 | RTSS shows perfect numbers; the Steam overlay says the frame rate fluctuates about ±10 FPS |
| Uncapped, almost 240 FPS | PC latency about 13-14 ms, fluctuating "like waves" |
| Capped at 220 | PC latency dropped: a GPU at 100% adds latency; capping gives it room |
| Myth checked | "three frames of latency", 30-50 ms: not what he measures; limiters cost "a few milliseconds" |

## Limiters at 120 FPS

| Limiter | PresentMon 1% low and pacing | Other spoken values |
|---|---|---|
| RTSS Async (default) | 1% low about 112-113; frame-time graph flat but not smooth | FPS display 1% low tracks VRR fluctuation; FrameView's 1% low matches it |
| RTSS Front Edge Sync, frame-presentation point, ring buffer, passive waiting off (active waiting, more CPU load) | 1% low one FPS under 120; FPS display 116.00 | "beautiful" animation error; PC latency "a little bit higher", not 20-30 ms; VRR "amazing" |
| RTSS Back Edge Sync | a little worse, close to Async | higher animation error; "not a big fan" |
| Special K, default limiter | very similar to Async, maybe slightly better | PC latency barely higher; VRR fluctuation about 10 FPS, worse than Front Edge Sync |
| Special K, Normal (optimized for V-Sync off) | 1% low one FPS lower, FrameView 117-118: "very, very slightly" better than Front Edge Sync | animation error under 10 ms; total latency from about 36 to about 40 ms; also good with VRR |
| Framepacer (paid, early access, Steam) | 120 FPS with a 119 1% low; flat frame time | latency slightly lower than Special K; "it definitely does something", not placebo; auto-detects games only |
| Radeon Chill (both values equal) | very similar to Async | very low latency; driver-level, safe in online games |
| AMD FRTC (global only) | FrameView 1% low "perfect", 119 when still | "huge" latency; VRR within 1 Hz or less, the most stable besides V-Sync; PresentMon's overlay breaks with it (shows 130) |
| V-Sync | FPS display and present perfect; 1% low not perfect; animation error high | VRR fixed at 120 Hz, no flicker; latency high; "for some people V-Sync is the smoothest" |
| CapFrameX beta | about 10 FPS lower 1% low | — |
| Linux, MangoHud early limiter | refresh fluctuation shown on screen | his favourite, in KDE Plasma desktop mode |

- Special K exposes three measurement points (frame start, frame submit, frame pace), which explains why tools disagree (agrees with video 254).
- A bad VRR example from a viewer: a 70 FPS demo swung between 70, 140 and 240 Hz; another viewer's desktop ran from 60 to 300 Hz.
- Cyberpunk's own limiter, after a recent update, is "almost identical to Async" and "top tier"; with a limiter like that a third-party tool is unnecessary unless VRR is unstable.
- He finds VRR most stable on cheaper, slower monitors with a narrow range, and less so on 300-500 Hz monitors, G-Sync Ultimate included.

## Creator's conclusions

- The only way to know the best limiter is to test it on one's own PC and game.
- Single-player: Front Edge Sync, Special K Normal and Framepacer are all near perfect at a few milliseconds of latency. Online: the in-game or a driver limiter (Chill), since third-party tools risk bans (a Reddit user reported a ban with an Afterburner beta).
- AMD FRTC may be the best choice for unstable or broken VRR, at a large latency cost.

## Relevance to the build

- Settles the RTSS Reflex disagreement in [display-and-settings.md](../analysis/display-and-settings.md): on a Radeon, RTSS's Reflex mode does not run and falls back to Async, as video 241 says.
- Adds Special K Normal, Framepacer and Chill to the limiter table, with the latency cost stated as about 4 ms total for the smoothest software limiters.
- A Radeon owner can use Radeon Chill for online games with no ban risk, at about Async quality.
