# 254 · Hardware Accent: why every app shows different 1% lows

- **Channel:** Hardware Accent
- **Title:** Why All Apps show Different 1% Lows and what is most accurate?
- **URL:** https://www.youtube.com/watch?v=aNOi1X8vfe8
- **Date:** 2026-05-26 (11 min)
- **Transcript:** `sources/transcripts/20260526_why-all-apps-show-different-1-lows-and-what-is-mos_aNOi1X8vfe8/`
- **Captions:** auto-generated (`en-orig`). "front end sync" is RTSS Front Edge Sync; "Async" is RTSS Async; "Big Boss" is viewer BigBoss 3691 from video 253.
- **Sponsor:** none spoken.
- Related: follow-up to video 253; same topic in videos 258 and 259; videos 241 and 242 are related Hardware Accent videos.
- An explainer with on-screen overlays; no FPS value is spoken except the 120 FPS cap.

## Test setup

| Item | Value |
|---|---|
| GPU | AMD Radeon (model not spoken) |
| Game | not named |
| FPS cap | 120 (RTSS) |
| Overlays shown together | RTSS, Nvidia FrameView (works on AMD), Steam overlay |
| Other tools tried (not shown together, they interfere) | Intel PresentMon, MSI Afterburner, Special K, CapFrameX, FPS Monitor, AMD and Nvidia driver overlays |

## Results: where each tool measures

| Tool | Where it seems to measure | Shows perfect numbers with |
|---|---|---|
| Steam overlay | very early, CPU side | RTSS Async |
| RTSS | user-selectable "frame time calculation point": frame start (CPU) or frame presentation (closer to the GPU) | a limiter acting at the same point |
| Nvidia FrameView | very late, GPU side | V-Sync |
| Monitor (VRR Hz readout) | latest point | V-Sync (fixed refresh) |
| CapFrameX | RTSS for the frame-time graph, PresentMon for the numbers | can show a perfect graph with a bad 1% low |

## Results: limiter vs tool (120 FPS)

| Limiter | RTSS calculation point | RTSS | Steam overlay | FrameView |
|---|---|---|---|---|
| RTSS Front Edge Sync | frame presentation | perfect | not stated | not stated |
| RTSS Front Edge Sync | frame start | "slightly worse" | unchanged | unchanged |
| RTSS Async | frame start | perfect | perfect | 1% low "way lower" |
| V-Sync only (caps at max refresh) | not stated | in between | bad | perfect |
| RTSS Async + V-Sync together | not stated | perfect | perfect | perfect |

- Average FPS was "kind of the same" in all tools; only the 1% low differed.

## Creator's conclusions

- Each tool measures at a different stage of the frame "assembly line" (Gamers Nexus' latency diagram). A limiter at one stage looks perfect when measured there and desynchronises later (related to animation error).
- With fixed refresh (V-Sync), pacing has to be perfect or a frame repeats and every drop is felt; that is why VRR (FreeSync, G-Sync) feels good.
- Windows and Linux 1% lows are not comparable, since the tools measure at different points; averages are "kind of safe" to compare.
- Limiters still help: aim for improvement, not perfect numbers.
- Stacking limiters to force perfection adds "crazy latency" and can cause problems; use one limiter, the one that feels best.

## Relevance to the build

- Radeon + FreeSync: one limiter only (an RTSS cap a few FPS below refresh, video 253) with FreeSync on; no limiter stacking.
- Read 1% lows in other notes as tool-specific: compare them within one reviewer's chart, not across channels, tools or operating systems. Averages carry across better.
