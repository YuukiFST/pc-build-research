# 261 · Ancient Gameplays: Hardware-accelerated GPU scheduling on vs off, RX 7000 and 9000

- **Channel:** Ancient Gameplays (Fabio)
- **Title:** Hardware Accelerated GPU Scheduling ON vs OFF - RX 7000 & 9000 Benchmarks
- **URL:** https://www.youtube.com/watch?v=WN00S1KErfA
- **Date:** 2026-11-25 (14 min)
- **Transcript:** `sources/transcripts/20261125_hardware-accelerated-gpu-scheduling-on-vs-off-rx-700_WN00S1KErfA/`, YouTube's automatic captions, first pasted by the user from the transcript panel on 2026-11-27 (the download script hit HTTP 429), then read with the panel script (`scripts/yt_panel_transcript.py`) on 2026-11-27; the script's text matches the paste and adds only the end-screen cues.
- **Captions:** automatic. "hacks", "hags", "hogs" and "hugs" are HAGS; "RX970 XT" is the RX 9070 XT; "the LSS" is DLSS.
- **Sponsor:** a software-key store (not recorded).
- The runs were made "more than a month" before upload, by the creator's brother. Most values are on-screen charts.

## Test setup

| Item | Value |
|---|---|
| GPUs | RX 9070 XT, RX 7900 XTX |
| Resolutions | 1440p, 4K |
| Games | 11 |
| CPU, RAM, driver | not spoken |
| Margin of error | the creator uses 2% at most |

## Background (spoken)

- HAGS shipped in 2020 for Windows 10; AMD's first driver with it was 20.5.1 beta for the RX 5700 XT, and AMD said the RX 6000 series gained nothing from it.
- DLSS frame generation requires HAGS; AMD frame generation does not.
- HAGS moves scheduling from the OS to the GPU to cut CPU load; Nvidia benefited most because its driver schedules more on the CPU (higher overhead).

## Results, HAGS on vs off

| Game | 1440p | 4K |
|---|---|---|
| Cyberpunk 2077 (RT) | 9070 XT no change; 7900 XTX better with HAGS on (avg and 1% lows) | on slightly better on both, within the margin of error |
| Control Resonant | 9070 XT no change; 7900 XTX slightly better avg, +5% 1% lows with HAGS on | 7900 XTX better with HAGS **off** |
| Arc Raiders | 9070 XT no change; 7900 XTX slightly better with on | small drop in 1% lows with on, possibly a stutter in the runs |
| Forza Horizon 6 | within margin; 7900 XTX tends to be better with on | all equal |
| Fortnite (replay) | 9070 XT better avg and 1% lows with on; 7900 XTX better avg, lower 1% lows | 7900 XTX level; 9070 XT still better with on |
| PUBG: Battlegrounds | 7900 XTX +6% avg; 9070 XT +7% avg and +28% 1% lows, reaching the 7900 XTX's smoothness | 9070 XT +37% 1% lows with on |
| S.T.A.L.K.E.R. 2 | about equal; 7900 XTX slightly up with on | same |
| Mortal Shell 2 | both slightly higher avg with on; the 9070 XT gain is above the 2% margin | same |
| Resonance: A Plague Tale (series) | on: +4% (9070 XT), +3% (7900 XTX) | on slightly better |
| Resident Evil Requiem | 9070 XT equal; 7900 XTX smoother with **off** (fewer stutters) | both slightly higher 1% lows with off |

**11-game average:** at most a 3% difference, within the margin of error at 4K. HAGS on is the better default.

## Creator's conclusions

- Leave HAGS on. The gains come in high-FPS, CPU-driven games (PUBG, Fortnite), and HAGS seems to cut CPU overhead more on the RX 9000 series.
- He expects more gains in CPU-dependent but not CPU-heavy games (League of Legends) and about the same in CPU-heavy ones (Battlefield, Call of Duty); those were not tested, and Battlefield 6 bots were removed.
- HAGS off can help in VR, mostly on older cards, or for one specific game's issue. RX 7000 and 9000 owners (2022 and newer) need not turn it off.

## Relevance to the build

- Settings for the Radeon builds: keep HAGS on in Windows; it costs nothing on average and adds up to +28-37% in 1% lows for an RX 9070 XT in PUBG. Recorded in [display-and-settings.md](../analysis/display-and-settings.md).
- No part pick changes.
