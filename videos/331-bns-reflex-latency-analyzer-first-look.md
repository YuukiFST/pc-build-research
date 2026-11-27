# 331 · Battle(non)sense (2020): Nvidia Reflex Latency Analyzer, first look

- **Channel:** Battle(non)sense (Chris)
- **Title:** NVIDIA Reflex Latency Analyzer - First Look
- **URL:** https://www.youtube.com/watch?v=OxEMham8GKY
- **Date:** 2020-10-13 (9 min)
- **Transcript:** `sources/transcripts/20201013_nvidia-reflex-latency-analyzer-first-look_OxEMham8GKY/`
- **Captions:** the caption download hit HTTP 429, so the transcript was read from YouTube's watch-page transcript panel with agent-browser (`scripts/yt_panel_transcript.py`) on 2026-11-27. The text is clean; cue end times in `transcript.srt` are approximate.
- **Sponsor:** not sponsored (stated); access to the hardware was not conditional on making the video.
- **Age and versions:** October 2020. Pre-production Asus 360 Hz monitor, beta GeForce Experience build, pre-production firmware on the Razer and Asus RLA mice. Customs delays cut his hands-on time before the embargo.
- **Type:** a hands-on first look at the tool; no game latency results are spoken.

## What the Reflex Latency Analyzer (RLA) is

- An LDAT-like latency tester built into the G-Sync processor of the 2020 360 Hz monitors from Acer, Alienware, Asus and MSI, aimed at gamers; LDAT is a reviewer tool that "still requires a lot of experience and time".
- Before LDAT: an LED wired to the mouse switch, a high-speed camera, and frames counted by hand.

## Setup and readouts

| Step or readout | Detail |
|---|---|
| Connection | monitor's USB cable to the PC; mouse into the monitor's pass-through USB port, where RLA listens for the click |
| Enable | monitor OSD: G-Sync processor, Nvidia Reflex Latency Analyser, PC and Display Latency on; "Show Monitoring Rectangle" shows the detection area |
| Monitor OSD | current refresh rate and last PC + display latency (not system latency: excludes the mouse) |
| Monitoring area | the default size and position was too big and gave false results; easy to fix |
| GeForce Experience overlay (Alt+R) | frame rate; present-call queue to GPU execution; render queue to frame completion; monitoring-area position; mouse latency (from an RLA mouse); OS receiving the click to on-screen result; whole end-to-end latency; averages over 20 samples |
| Unsupported but Nvidia-tested mouse (e.g. Logitech G203) | mouse latency taken from Nvidia's database average, so system latency still shown |
| Untested, unsupported mouse | "unsupported" message; PC + display latency only, no system latency |

## Numbers spoken

| Item | Value |
|---|---|
| Default sample size of the overlay average | 20 clicks (fire "more than 20 times" for an average) |
| Mouse polling rate changed | 1,000 Hz to 125 Hz |
| RLA mouse and system latency after that change | did not change (bug); with LDAT the change did affect system latency; Nvidia said this is not intended behaviour |
| USB ports on the monitor | 2, only 1 wired for RLA, unlabelled |

## Creator's conclusions

- Good first impression: very user-friendly, measured system latency was accurate against LDAT (which he had found as accurate as his high-speed camera), no glaring issues apart from the polling-rate bug.
- Requests sent to Nvidia: sample size above 20 with the count shown; standard deviation; overlay in screenshots; logging to a text file; a quick reset (today you must disable and re-enable RLA); overlay opacity and text size; a label on the RLA USB port.
- A full review would follow the final hardware.

## Relevance to the build

- Feeds no decision: RLA needs a G-Sync module monitor and GeForce Experience, so it is unavailable to the Radeon builds and to FreeSync monitors (video 320 adds that G-Sync Compatible / FreeSync monitors do not have it).
- Useful as method context: it agrees with videos 320 and 321 that RLA tracks LDAT closely (373 µs and within 1 ms), and shows that a 20-click average without standard deviation is a thin sample, as in video 299's 80-90 passes per test.
- Related notes: videos 320 and 321 (RLA validated against LDAT), video 327 (Reflex with G-Sync), video 299 (GN's camera-based method).
