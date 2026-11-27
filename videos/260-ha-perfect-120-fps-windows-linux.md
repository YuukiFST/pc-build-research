# 260 · Hardware Accent: perfect 120 FPS on Windows and Linux

- **Channel:** Hardware Accent
- **Title:** Perfect 120 FPS on Windows & Linux (What I Learned)
- **URL:** https://www.youtube.com/watch?v=G_rexUfkoho
- **Date:** 2026-03-01 (20 min)
- **Transcript:** `sources/transcripts/20260301_perfect-120-fps-on-windows-linux-what-i-learned_G_rexUfkoho/`
- **Captions:** auto-generated (`en-orig`). "A since" and "asyncs" are RTSS's Async limiter; "Every Fin O Led" is a channel name the captions mangle; "go over lace" is Goverlay; "Casio OS, Bodhi Gentoo" reads as CachyOS and other distros (inference); "starters" is stutters.
- **Sponsor:** none spoken.
- Follow-up to his "perfect 60 FPS" video. No latency measurement; results are overlay readings, mostly on screen.
- Related Hardware Accent limiter and frame-pacing notes: videos 246, 247, 248, 249, 256, 257.

## Test setup

| Item | Value |
|---|---|
| PC | Radeon RX 7900 XTX, Ryzen 7 7800X3D |
| OS | Windows and SteamOS (Linux) |
| Games | Cyberpunk 2077 (1080p, low settings), Counter-Strike, Resident Evil 9, Nioh 3, Dead Space |
| Windows tool | MSI Afterburner + RTSS, Async limiter, frame rate limit on, "enable passive waiting" unticked (active waiting) |
| Linux tool | MangoJuice, limiter "early", V-Sync unset |
| Hotkeys | Shift+F4 begin recording (resets counters and graph), Shift+F2 hides the graph; Shift+F1 cycles MangoJuice limiters |
| Background load | OBS recording and Chrome with several YouTube tabs open ("1% low killer") |

## Results (spoken)

| Game | Limiter | FPS | 1% low / graph |
|---|---|---|---|
| Cyberpunk 2077 | none | 250, "almost 300" | 30-40 1% low, "horrible" delta |
| Cyberpunk 2077 | in-game limiter 120 | 120 average | 1% and 0.1% lows not stable, graph not flat |
| Cyberpunk 2077 | in-game V-Sync at 120 | "even worse" | worse than the in-game limiter |
| Cyberpunk 2077 | RTSS Async 120 | 120 | flat graph, stable 1% and 0.1% lows |
| Counter-Strike | none | more than 300 | serrated graph, lower 1% low |
| Counter-Strike | RTSS / MangoJuice 300 | 300 | flat graph, higher 1% low than uncapped |
| Resident Evil 9 | RTSS / MangoJuice | 120 | "perfect" |
| Nioh 3 | Windows | about 60 | dips in some places; worse on Linux |
| Dead Space | RTSS (Windows) | not spoken | stutters remained, "quite bad" |
| Dead Space | MangoJuice (SteamOS) | not spoken | stutters "pretty much fixed", flat most of the time |

- MangoJuice lets him type 118 manually; options are "early" or "late", early works better for him.
- An in-game cap lowers the average but leaves the 1% low where it was; only RTSS or MangoHud limiters raised it.
- Special K's limiter showed a perfectly flat graph in Special K while Afterburner's graph was not flat for the same run; he does not know which is right.

## Limiters available on a Radeon PC (his list)

| Source | Limiters |
|---|---|
| Game | in-game limiter, in-game V-Sync |
| AMD Adrenalin | Radeon Chill (separate moving/still caps; he sets both equal), Frame Rate Target Control, V-Sync, FreeSync on/off |
| Windows | VRR toggle |
| RTSS | four (Async, Front edge, Back edge, Reflex) |
| Special K | own limiter with several modes |
| Monitor/TV | its own frame handling |

- An 8-year-old comment by a self-described AMD developer: FRTC paces frames at display; Chill paces frame submission to the GPU. Limiters act at different points of the pipeline, so pacing and latency differ.

## Creator's conclusions

- Frame pacing matters more than average FPS: a perfect 60 can feel better than an uneven 200.
- Lowering FPS "pretty much always adds latency"; he still caps to avoid tearing, as does Frame Chaser (whose limiter he does not know).
- Avoid ticking many Afterburner sensors (per-core CPU, power): polling sensors can cause stutters.
- A controller feels smoother than a mouse at the same FPS; 60 FPS on a controller can feel smoother than 120 FPS on a mouse.
- Monitors and TVs pace frames differently; a faster pixel response can make 60 FPS look worse. His 120 Hz TV looks smoother than his cheap PC monitor.
- Favourite: Linux with MangoHud "early"; on Windows, RTSS Async or Radeon Chill.

## Relevance to the build

- Radeon settings to try: RTSS Async cap just below refresh with active waiting, or Radeon Chill with both values equal; in-game limiters and in-game V-Sync gave worse 1% lows here. Latency of each is in video 256.
- 1% lows in other notes are sensitive to background apps, overlay sensor polling and the limiter; uncapped 1% lows (30-40 on 250-300 FPS here) are not comparable to capped ones.
- Monitor choice affects perceived pacing beyond refresh rate (his claim, no measurement).
- Overlay readings only, with OBS and Chrome running; no latency data in this video.
