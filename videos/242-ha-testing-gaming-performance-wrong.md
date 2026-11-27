# 242 · Hardware Accent: Are we testing PC gaming performance wrong?

- **Channel:** Hardware Accent
- **Title:** Are We Testing PC Gaming Performance Wrong?
- **URL:** https://www.youtube.com/watch?v=LhjloQ-ORnE
- **Date:** 2026-11-10 (16 min)
- **Transcript:** `sources/transcripts/20261110_are-we-testing-pc-gaming-performance-wrong_LhjloQ-ORnE/`, YouTube's automatic captions, first pasted by the user from the transcript panel on 2026-11-27 (the download script hit HTTP 429), then read with the panel script (`scripts/yt_panel_transcript.py`) on 2026-11-27; the script's text matches the paste and adds only the end-screen cues.
- **Captions:** automatic. "Intel present", "interresentment" and "present mode" are Intel PresentMon; "Revat Tuner" is RivaTuner Statistics Server (RTSS); "front edge sync" is RTSS Front Edge Sync.
- A method video: the graphs are on screen and few numbers are spoken. Related notes: videos 241, 254, 259 (1% lows across tools), 245 (VRR refresh swings under a limiter).

## Test setup

| Item | Value |
|---|---|
| Game | Grand Theft Auto IV (a copy given by a viewer) |
| Limiter | RTSS Front Edge Sync through MSI Afterburner, 60 FPS (YouTube records at 60 FPS); a 100 FPS cap in the VRR demo |
| Display | 120 Hz TV with VRR and a live refresh readout |
| Tools | RTSS overlay, PresentMon overlay and CSV, CapFrameX and FrameView files (all built on PresentMon) |
| Input | controller (slow Digital Foundry-style pan) and mouse |
| CPU, GPU | not spoken |

## What the creator shows

| Point | Spoken detail |
|---|---|
| What a 1% low is | 1% of the frames are slower, not 1% of the time with lower FPS; 1% highs exist too |
| CS2, 360 FPS cap, several limiters | identical 360 FPS average with different 1% lows; a worse 1% low came with higher 1% highs, so pacing differs while performance is equal (a friend's data) |
| How FPS is computed | from the average frame time of a sample; at a 30 FPS cap each frame is about 33 ms but not identical; tools pick different samples and get different numbers |
| Measurement points | PresentMon records frame times at simulation start (CPU), at present to the GPU, and at display change (when the frame reaches the screen); many people take the display-change one as closest to feel |
| What RTSS and Afterburner show | one of the first two points, chosen in settings; never the display-change point |
| GTA IV at 60 FPS, controller | RTSS: perfect numbers and a flat graph; a small stutter at the 0.1% low; "okay, but it's not smooth" |
| GTA IV at 60 FPS, mouse | "unplayable", "horrendous": the game's mouse handling, not the FPS, which no tool shows |
| GTA IV, PresentMon | the present-side frame-time graph is flat, like RTSS; the display-change graph (orange) swings "like shark teeth", sometimes perfect and sometimes not; feels "like 40 FPS maybe" |
| VRR flicker | the display-side spikes match VRR flicker and refresh swings, likely on OLED and VA panels |
| HUB's FSR frame generation test | HUB used PresentMon display times (CapFrameX cannot show present and display frame times together); the displayed refresh swung about 40 Hz down and 40 Hz up, about 80 Hz in total |
| VRR readout, 100 FPS cap on 120 Hz | refresh unstable and touching 119 Hz, the maximum, which turns VRR off; 20 FPS under maximum still "pretty much broken" |
| VRR readout, 60 FPS cap | mostly stable, but occasionally jumps to 80 Hz or drops VRR for a moment |

## Creator's conclusions

- RTSS or Afterburner alone is "not enough": add PresentMon's display-change frame times, ideally all three graphs, plus the monitor's refresh readout.
- He shares his RTSS overlay config with PresentMon's FPS-present and FPS-display fields on his Discord; RTSS standalone loads them under Setup, Plugins, Overlay.
- "We were testing games very, very wrong."

## Relevance to the build

- No part changes. It adds a reading rule to [display-and-settings.md](../analysis/display-and-settings.md): a flat RTSS graph can hide display-side stutter and VRR swings, so check display-change frame times or the monitor's refresh readout (agrees with videos 245 and 259).
- The "cap a few FPS under maximum refresh" rule did not hold in GTA IV: a cap 20 FPS under 120 Hz still touched 119 Hz. It is one game on one TV; the rule stays, with the refresh readout as the check.
