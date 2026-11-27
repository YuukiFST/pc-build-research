# 248 · Hardware Accent: Framepacer vs RTSS vs AMD

- **Channel:** Hardware Accent
- **Title:** Framepacer vs RTSS vs AMD: Ultimate Frame Pacing & VRR Stability Test
- **URL:** https://www.youtube.com/watch?v=pKGG9L2apvM
- **Date:** 2026-08-25 (17 min)
- **Transcript:** `sources/transcripts/20260825_framepacer-vs-rtss-vs-amd-ultimate-frame-pacing-vrr_pKGG9L2apvM/`, YouTube's automatic captions, first pasted by the user from the transcript panel on 2026-11-27 (the download script hit HTTP 429), then read with the panel script (`scripts/yt_panel_transcript.py`) on 2026-11-27; the script's text matches the paste and adds only the end-screen cues.
- **Captions:** automatic. The first 1.5 minutes are a comedy skit. "Revat/Viva tuner" is RTSS; "in gay limiter" is the in-game limiter.
- A follow-up to video 249 (Framepacer review), answering viewers' questions and measuring it against RTSS and AMD FRTC.

## Test setup

| Item | Value |
|---|---|
| Game | Cyberpunk 2077 at 1080p (4K screen set to 1080p for performance) |
| Cap | 100 FPS for every limiter |
| Display | 120 Hz with VRR; refresh filmed with a phone |
| Tools | RTSS through Afterburner (right), Nvidia FrameView (top left, 1% low and PC latency) |
| Background | OBS and a web browser running |
| Uncapped PC latency | 13 ms |
| Latency estimate | he adds about 20 ms for mouse and monitor to PC latency |
| GPU | Radeon (AMD FRTC is used); model not spoken |

## Results at 100 FPS

| Limiter | FrameView 1% low | VRR refresh | PC latency (estimated total) |
|---|---|---|---|
| In-game | 90-94 | about ±7 Hz, "quite erratic" | about 20 ms (about 40) |
| RTSS Async (default) | about the same as in-game, maybe a little better | a little more stable than in-game, or the same | about identical to in-game |
| Framepacer | higher; about 97 (96-97) without OBS and the browser | the most stable of the software limiters | 24 ms (about 45) |
| RTSS Front Edge Sync (frame-presentation point) | 4 FPS under 100 (about 96) | 2-3 Hz, "really, really stable" | slightly above in-game, the same as Framepacer |
| AMD FRTC | "perfection" | "the best I've ever seen" | 44 ms vs 20 (about 65 vs 45) |

- RTSS reads its own cap as perfect because it limits and measures at the same point; FrameView is the cross-check.
- Lower FPS makes VRR more stable: at 60 Hz Front Edge Sync would hold "way more stable".
- Cyberpunk's in-game limiter is "much better than it used to be"; the game or AMD's driver changed it.

## Framepacer: viewers' questions

| Question | Answer |
|---|---|
| Better than RTSS? | They differ; if he had to keep one, MSI Afterburner with RTSS, for its options |
| Safe for online games? | No: not whitelisted by anti-cheat and adds latency |
| Limits | one mode, no manual game selection, Steam-only (must run with Steam), paid ("a coffee") |
| Trust | closed source; a viewer's AI check found AI in the store art but no proof of AI-written code; he cannot confirm either |

## Creator's conclusions

- His sweet spot: RTSS Front Edge Sync and Framepacer, about equal in pacing and latency.
- AMD FRTC is the most stable for VRR but AMD-only ("5-10% of people") and heavy.
- The extra ~5 ms (40 to 45 ms total) of a pacing limiter matters little in single-player and a lot for some competitive players; the cost shrinks at higher FPS.

## Relevance to the build

- Puts numbers on the limiter row of [display-and-settings.md](../analysis/display-and-settings.md): Front Edge Sync or Framepacer cost about +4 ms PC latency at 100 FPS for a 1% low about 6 FPS higher than the in-game limiter; FRTC costs about +24 ms.
- For the Radeon builds: free RTSS Front Edge Sync matches the paid Framepacer here, so Framepacer is not needed (inference from this result).
