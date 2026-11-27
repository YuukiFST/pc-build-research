# 249 · Hardware Accent: Framepacer, a one-click FPS limiter for frame pacing

- **Channel:** Hardware Accent
- **Title:** Framepacer: One Click for Perfect Frame Pacing (Finally)
- **URL:** https://www.youtube.com/watch?v=e-eghCrS2g0
- **Date:** 2026-08-24 (18 min)
- **Transcript:** `sources/transcripts/20260824_framepacer-one-click-for-perfect-frame-pacing-fina_e-eghCrS2g0/`
- **Captions:** auto-generated (the transcript header lists `en`). "productivity" is the captions' word for performance (frame-time spikes); "iron" is slang for hardware; "frame rates" in the closing reads as frame pacing (inference from context).
- **Sponsor:** none spoken. He bought the app himself and gives away 20 free Steam keys supplied by the developer through his Discord.
- A hands-on review with no measured latency or 1% low numbers spoken; the frame-time graphs and the refresh-rate readout are on screen only.
- Related Hardware Accent limiter and frame-pacing notes: video 256 (limiter latency: RTSS, Special K, Radeon Chill), 257 (console-like 30 FPS with RTSS Front edge sync), 260 (perfect 120 FPS on Windows and Linux), 248 (Framepacer vs RTSS vs AMD, measured).

## Test setup

| Item | Value |
|---|---|
| Game | Resident Evil (title not named; its in-game limiter offers only 60 and 120 FPS) |
| Display | 120 Hz with VRR; also discussed without VRR |
| Limiters compared | uncapped, in-game 60 FPS limit, Framepacer |
| Input | controller and mouse/keyboard |
| GPU, CPU, vendor | not spoken; the video does not say whether Framepacer runs on Radeon |
| App | Framepacer, paid, early access, sold as a Steam key |

## Results (spoken, graphs on screen only)

| Configuration | Frame-time graph | VRR refresh stability |
|---|---|---|
| Uncapped | very unstable, each frame a different duration | not spoken |
| In-game limiter, 60 FPS | "much better, but not perfect"; spikes at doors, corridors, stairs | "quite unstable": refresh does not hold 60 Hz |
| Framepacer, 60 FPS (opening demo set to 67) | flat; the same double door passes with no spike | "literally one FPS" of fluctuation, "perfect" for VRR |
| In-game limiter + Framepacer together | not shown; "do not combine two different limiters" | not spoken |

## Cap values he recommends

| Case | Cap |
|---|---|
| VRR on, 120 Hz screen, no frame generation | 116 FPS (below max so VRR stays on) |
| VRR on, 120 Hz, Lossless Scaling frame generation 2x | 58 FPS base (cap the pre-multiplication rate) |
| Energy saving | 30, 24 or 40 FPS |
| VRR off, 120 Hz | an integer fraction of refresh: 120, 60, 40, 30, 15 |
| 144 Hz screen | 72 (half) or 36 (quarter) |
| 120 Hz screen | 30 FPS "is good"; 40 FPS "much better than 30" |
| "Shock therapy" (play at very low FPS briefly so 30-60 feels smooth) | 15 FPS, 10 FPS or lower, a few seconds, mouse makes it worse |

- 40 FPS could not be shown because YouTube records in a 60 FPS container.
- The in-game 120 FPS option "rests against" the 120 Hz maximum and turns VRR off, so it is useless for VRR.

## Latency, price and limitations

| Item | Spoken |
|---|---|
| Added latency | "a little", "quite a bit" less than V-Sync; "nothing" for single-player; no ms value spoken |
| Versus consoles | he believes consoles add more latency than Framepacer (opinion, not measured) |
| Algorithm | feels "very similar, almost identical" to RTSS Front edge sync; also similar to Special K's alternative limiter |
| Smoothness rank | not the smoothest, but smoother options have "such high latency"; his "golden mean" |
| Price | "the price of a very expensive coffee from Starbucks"; no number or currency spoken |
| Licence | paid, early access, Steam key; 20 keys given away |
| Bug | pacing and VRR stability are better with the window minimised; no overlay, no transparency |
| Options | one algorithm, no choice of limiter modes |
| Best use | single-player, controller; works with and without VRR |

## Creator's conclusions

- Framepacer is a one-click limiter with frame pacing close to RTSS Front edge sync and the best VRR refresh stability of the limiters he showed, at a small latency cost.
- Simpler than MSI Afterburner + RTSS, where the limiter, the metrics and the benchmark hotkey sit in two apps with many settings that can be misconfigured.
- Not perfect and still in early access; he recommends it.

## Relevance to the build

- No latency in ms and no 1% low numbers: for limiter latency on this channel use video 256 (RTSS Async 25 ms vs VRR alone 20 ms at 120 Hz). Since he equates Framepacer with RTSS Front edge sync, its latency should sit near Front edge sync in video 256, which is above Async (inference).
- Radeon support is not stated. Framepacer would be an extra paid tool; the free path for a Radeon + FreeSync build stays RTSS (Async or Front edge sync) or Radeon Chill, per videos 256 and 260.
- Rules that carry over to the build: one limiter at a time; with FreeSync, cap a few FPS under max refresh (116 on 120 Hz); without VRR, cap at an integer fraction of refresh; on a 144 Hz monitor, 72 FPS is the half-refresh target.
- Monitor: he notes some monitors' VRR flickers or holds refresh poorly, so VRR quality (flicker, refresh stability) is worth checking when a monitor is picked.
- Video 248 measures it: at 100 FPS Framepacer and RTSS Front Edge Sync tie at 24 ms PC latency with a 1% low near 96-97, against 20 ms and 90-94 for the in-game limiter. It runs on a Radeon (videos 247, 248).
