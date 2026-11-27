# 257 · Hardware Accent: making 30 FPS on PC feel like console 30 FPS

- **Channel:** Hardware Accent
- **Title:** How I made 30FPS on my PC feel like console 30FPS.
- **URL:** https://www.youtube.com/watch?v=rOlTAmXYxX8
- **Date:** 2026-05-13 (18 min)
- **Transcript:** `sources/transcripts/20260513_how-i-made-30fps-on-my-pc-feel-like-console-30fps_rOlTAmXYxX8/`
- **Captions:** auto-generated (`en-orig`). "this app" is RivaTuner Statistics Server (RTSS), bundled with MSI Afterburner; "48 Hz 220 Hz" reads as "48 Hz to 120 Hz" (inference; the captions may also mean 220 Hz); "lossless scaling up" is the Lossless Scaling app.
- **Sponsor:** none spoken.
- A how-to with no benchmark numbers beyond the overlay; the game is not named in the captions (on screen only).
- Related Hardware Accent limiter and frame-pacing notes: videos 246, 247, 248, 249, 256, 260.

## Test setup

| Item | Value |
|---|---|
| PC | his own (RX 7900 XTX per videos 256 and 260) |
| Display | a TV (Hisense, one of three screens); VRR range spoken as "48 Hz 220 Hz" (see Captions) |
| Resolution | 4K, to make the GPU work hard; FPS still well above 30 uncapped |
| Limiter | RTSS (via MSI Afterburner), 30 FPS, Front edge sync |
| Recording | OBS on the same PC (adds small stutters); video in a 60 FPS container |
| Input | controller vs mouse and keyboard |

## Settings and spoken values

| Setting | Value or finding |
|---|---|
| RTSS limit | 30 FPS, Front edge sync: flat graph, fixed 1% and 0.1% lows |
| Alternative cap | 60 FPS ("usually my goal"), same flat graph |
| Uncapped at 4K | frame pacing "pretty horrible" (partly OBS) |
| With VRR | e.g. 35 FPS works better, screen follows FPS; "adds a little bit of latency", worth it |
| V-Sync with VRR | no visible difference on or off; without VRR it is needed to avoid tearing |
| 30 FPS on VRR | VRR drove the screen to 90 Hz (frame multiplication) |
| 30 Hz vs higher refresh at 30 FPS | "absolutely not" better; higher refresh = lower input lag |
| 120 vs 144 Hz at 30 FPS, V-Sync, no VRR | felt the same |
| 30 vs 40 FPS | "night and day", 40 much better; benefit needs 120 Hz, ideally VRR; a 60 Hz screen without VRR loses it |
| Frame generation (in-game) | cap at the output rate, e.g. 60 FPS when doubling from 30 |
| Lossless Scaling | cap at the base rate (e.g. 30), then multiply; costs base FPS, input lag and VRAM |
| Hisense TV | has a 240 Hz mode that drops to 1080p |
| RAM check | Task Manager > Performance > Memory; his BIOS (ASUS) had EXPO/XMP disabled at 4800 MT/s |
| GPU temperature | check hotspot and memory, not GPU temp; his hotspot reached 100°C, fixed by repasting |
| VRAM readings | Windows and Steam overlay agree (over 17 GB at 4K); MSI Afterburner showed about 9 GB |
| "Shock therapy" | play 15 FPS for 1 minute (suggested 5 to 10 minutes), then 30 FPS feels fine |

## Creator's conclusions

- The two biggest factors are a flat frame-time graph (RTSS cap, Front edge sync) and a controller.
- Close background apps: a paused YouTube tab in a browser and OBS hurt frame pacing.
- Use VRR and the highest refresh rate; 30 Hz mode is worse.
- Push to 40 FPS if possible.
- OLED's fast response may make 30 FPS look like strobing (heard, not tested).

## Relevance to the build

- The user's build targets far above 30 FPS, so the 30 FPS tips matter little. The transferable rules: cap with RTSS for an even frame-time graph, keep VRR on, and use the highest refresh mode.
- Monitor requirement: a VRR range with low framerate compensation lets low FPS run at a multiple of the refresh (30 FPS shown at 90 Hz). LFC needs a max refresh at least about twice the minimum (general knowledge).
- The 100°C hotspot fixed by a repaste supports watching GPU hotspot and memory temperature in a 40°C room (inference).
- VRAM readings differ by tool (about 9 GB in Afterburner vs over 17 GB in Windows at 4K): VRAM numbers in other notes are tool-dependent.
