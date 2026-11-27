# 253 · Hardware Accent: Afterburner vs Nvidia FrameView, which 1% lows are real

- **Channel:** Hardware Accent
- **Title:** Afterburner vs Nvidia FrameView: Which 1% Lows Are Actually Real?
- **URL:** https://www.youtube.com/watch?v=kuDfpx4FBDY
- **Date:** 2026-05-22 (11 min)
- **Transcript:** `sources/transcripts/20260522_afterburner-vs-nvidia-frameview-which-1-lows-are-a_kuDfpx4FBDY/`
- **Captions:** auto-generated (`en-orig`). "front edge sync" is RTSS Front Edge Sync; "async" is RTSS Async; "Nvidia free view up" is Nvidia FrameView; "frame rate control target" is AMD Frame Rate Target Control (FRTC).
- **Sponsor:** none spoken.
- Related: the same channel on 1% low measurement in videos 254, 258 and 259; videos 241 and 242 are related Hardware Accent videos.

## Test setup

| Item | Value |
|---|---|
| GPU | AMD Radeon (model not spoken); he has no access to the Nvidia-only half/third/quarter-refresh V-Sync |
| Game | not named |
| Resolution | 1080p |
| Monitors | 120 Hz (main); 144 Hz FreeSync (second, for the VRR refresh readout) |
| Tools run together | RTSS (MSI Afterburner), Steam overlay, Nvidia FrameView (PresentMon-based, works on AMD GPUs) |
| Question from | viewer BigBoss 3691: Nvidia Inspector's fractional V-Sync looks perfect in FrameView and bad in RTSS |

## Results

### Latency (FrameView "PC latency")

| Setting | PC latency | Note |
|---|---|---|
| 1080p, FPS unlocked (GPU at 99-100%) | 16 ms | |
| RTSS lock at 220 FPS | lower than 16 ms | value on screen only, not spoken |
| V-Sync on, FPS unlocked | "very heavy" | value not spoken |
| V-Sync at 30 Hz | 180 ms | "unplayable"; he has not yet checked whether FrameView's latency is accurate |

- Hitting 99-100% GPU utilisation costs latency; a cap below the GPU's maximum lowers it.

### Which tool shows "perfect" numbers, per limiter (100 FPS cap on the 120 Hz screen)

| Limiter | RTSS calculation point | RTSS | Steam overlay | FrameView |
|---|---|---|---|---|
| RTSS Async | frame start | perfect | perfect | far off ("getting crazy") |
| RTSS Async | frame presentation | not perfect | unchanged (perfect) | far off |
| RTSS Front Edge Sync | frame presentation | perfect | not perfect | closer to RTSS than with Async |
| RTSS Front Edge Sync | frame start | not perfect | not stated | not stated |
| V-Sync (no cap) | either | not perfect; frame-time graph flat but "like sandpaper" | not perfect, up/down arrows far apart | perfect |
| AMD FRTC (latency "as heavy as V-Sync") | not stated | other apps "hate" it | other apps "hate" it | almost perfect |

- He caps at 100 rather than 120 on the 120 Hz screen because VRR needs "breathing room" below the refresh rate.

### Monitor refresh readout (VRR)

| Monitor | Limiter | FPS target | Refresh on the monitor |
|---|---|---|---|
| 144 Hz, FreeSync on | in-game limiter | 120 | swings about 10 Hz each way (about 20 Hz gap) |
| 120 Hz | in-game V-Sync (VRR still on) | 120 | locked; FrameView perfect, RTSS not perfect at either calculation point |
| not stated | AMD FRTC | 77 (he says 100 gives about the same) | 1-2 Hz up and down |

### Other tool disagreements

| Stat | Observation |
|---|---|
| GPU utilisation | Steam overlay "always" shows 100% recently, unlike RTSS |
| VRAM | every app shows a different number |

## Creator's conclusions

- All three apps "tell the truth from a different perspective": each measures the frame at a different point of the pipeline, so the 1% lows differ.
- A limiter applied at the same point the tool measures looks perfect there and less perfect elsewhere.
- In-game limiters seem to give the best latency and the worst frame pacing (monitor readout); V-Sync and FRTC give the steadiest refresh at a heavy latency cost.
- Per Gamers Nexus and an Intel developer, there is no correct place to measure; animation error remains whatever point is chosen.
- He keeps using MSI Afterburner because viewers expect it.
- He plans a separate video checking FrameView's PC latency against camera or click-to-photon tools.

## Relevance to the build

- Radeon + FreeSync: cap a few FPS below the refresh (he uses 100 on 120 Hz) with RTSS; avoid V-Sync and FRTC for responsiveness (180 ms at 30 Hz V-Sync, one reading, tool accuracy unverified).
- FrameView runs on Radeon and reports PC latency in some games: a free latency check, accuracy untested by him.
- 1% lows in other notes are comparable only with the same tool, calculation point and limiter; a "perfect" RTSS 1% low under an RTSS cap measured at frame start says little about what reaches the screen.
- Monitor: a refresh-rate (Hz) readout in the monitor's OSD is the most direct check of VRR pacing; worth having when the monitor is picked (inference).
