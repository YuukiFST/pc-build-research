# 259 · Hardware Accent: benchmarking might be broken (1% low problem)

- **Channel:** Hardware Accent
- **Title:** Benchmarking Might Be Broken (1% Low Problem)
- **URL:** https://www.youtube.com/watch?v=FxHmyAfT6bA
- **Date:** 2026-03-07 (4 min)
- **Transcript:** `sources/transcripts/20260307_benchmarking-might-be-broken-1-low-problem_FxHmyAfT6bA/`
- **Captions:** auto-generated (`en-orig`). "Frame Cap X" is CapFrameX; "typing the cup" is typing the cap; "Basite" is likely Bazzite, the Linux distribution (captions mangle it).
- **Sponsor:** none spoken.
- Related: posted a day after video 258; follow-ups in videos 253 and 254; videos 241 and 242 are related Hardware Accent videos.
- A short request for viewer advice; the values come from on-screen overlays.

## Test setup

| Item | Value |
|---|---|
| Tools compared | CapFrameX vs MSI Afterburner (RTSS) |
| Games | one stable game (not named), Cyberpunk 2077, Dead Space |
| Hardware | not stated |

## Results: 1% low gap between the two tools

| Game | Scenario | CapFrameX vs Afterburner 1% low |
|---|---|---|
| Not named | very stable frame-time graph | 6 FPS gap ("margin of error") |
| Cyberpunk 2077 | walking through doors, triggering dips | CapFrameX about 55 FPS lower |
| Dead Space | real stutters | one 1% low "almost double" the other (which tool is higher is on screen only) |

- No gap in average FPS is spoken.

## Creator's conclusions

- The gap grows with frame-time fluctuation: the tools agree on smooth games and disagree most where the 1% low matters.
- Quotes Gamers Nexus ("the whole frame times thing... it's all garbage") and says an Intel developer agrees.
- A 1% low can be raised by capping FPS, at a latency cost, so he compares it to a microphone's volume: important, but adjustable.
- He judges a game from its initial FPS and then locks FPS; he asks viewers which tool to use. On Linux the 1% low algorithm would differ again.

## Relevance to the build

- 1% lows from different tools differ by up to about 55 FPS in Cyberpunk 2077; compare 1% lows only within one reviewer's chart (see videos 253 and 254).
- Stutter-heavy games show the largest disagreement, so their 1% lows are the least comparable across sources.
