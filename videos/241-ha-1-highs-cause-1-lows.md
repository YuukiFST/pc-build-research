# 241 · Hardware Accent: how 1% highs cause 1% lows

- **Channel:** Hardware Accent
- **Title:** How Can 1% Highs Cause 1% Lows?
- **URL:** https://www.youtube.com/watch?v=F604eK_E5es
- **Date:** 2026-11-17 (10 min)
- **Transcript:** `sources/transcripts/20261117_how-can-1-highs-cause-1-lows_F604eK_E5es/`
- **Captions:** `en` per the transcript header (machine-translated feel). "1%low"/"1% minimum" is the 1% low; "hai"/"1% maximum" is the 1% high; "Way Solve" is a Hardware Unboxed Discord member (spelling not confirmed); "front edge sync" is RTSS Front Edge Sync; "NVIDIA Reflex Limiter" is RTSS's Reflex limiter mode.
- **Sponsor:** none spoken.
- Opens with a comedy skit (an AMD card is not "normal", buy a 5090); no data in it.
- Related: Hardware Accent's 1% low measurement notes, videos 253, 254, 258 and 259.

## Test setup

| Item | Value |
|---|---|
| Game | Counter-Strike 2 (a latency-test map: a black room with a small window) |
| Latency tool | a physical latency tester attached to the screen |
| GPU | AMD (model not spoken) |
| Overlay | Steam overlay, which shows average, 1% low (down arrow) and 1% high (up arrow) |
| Third-party chart | from "Way Solve" on the Hardware Unboxed Discord: Counter-Strike 2, every case capped at 360 FPS, comparing RTSS limiter modes |
| Recording | OBS running costs him FPS; he shows off-recording results on screen only |

## Results

### Third-party chart: same FPS cap, different limiters

| Item | Value |
|---|---|
| FPS in every case | 360 (capped) |
| RTSS limiter modes | four; Reflex mode works only on Nvidia and falls back to Async on AMD |
| Finding | the limiter with the lowest 1% low also has the highest 1% high; the two balance out, so all modes give the same 360 FPS average |

- Without the 1% highs (most test charts show only lows), that limiter would look like the worst one.

### Frame spacing example (drawing)

| Case | Frame interval | FPS equivalent |
|---|---|---|
| Even pacing at 100 FPS | 10 ms | 100 |
| Even pacing at 1000 FPS | 1 ms | 1000 |
| One frame arrives early: short gap | not spoken | 3000 (the 1% high) |
| The gap after it, made longer | not spoken | 400 (the 1% low) |

- A frame that arrives early makes one short gap (a 1% high) and one long gap (a 1% low). The reverse (a late frame first) also happens, but less often, per him.

### His Counter-Strike 2 test (while recording)

| Setting | Average FPS | 1% low |
|---|---|---|
| Uncapped | over 1000 | under 500 |
| Capped at 800 | 800 (cap) | higher than uncapped (value on screen only) |
| Off-recording, uncapped and capped | on screen only | capping raised the 1% low (values on screen only) |

## Creator's conclusions

- The 1% low is often a side effect of frames delivered too fast, not of slow hardware; a limiter that slows the fast frames raises the 1% low.
- You can only slow a frame that is too fast, never speed up one that is too slow; that is why capping proves the cause.
- Slowing fast frames adds some latency. The highest 1% highs usually give the lowest latency and the worst pacing; online players still pick that, single-player players may prefer a smoother option.
- V-Sync adds a lot of latency, but in single-player games it often adds less than in latency-optimised games like CS2.
- He uses RTSS Front Edge Sync for single-player games.
- A 1% low in CPU or game reviews may not measure the hardware.

## Relevance to the build

- Reading other notes: a low 1% low next to a high 1% high on the same average means uneven delivery (pacing), not a slow GPU or CPU. When comparing cards or CPUs on 1% lows, the result can depend on the limiter and on uncapped runs (consistent with videos 253, 254, 258, 259 on tool-dependent 1% lows).
- In most uncapped reviews the 1% low is measured with no limiter, so it mixes hardware limits with pacing noise; treat small 1% low gaps between parts as weak evidence (inference).
- Settings: on the user's Radeon, RTSS Reflex mode is not available (falls back to Async); for single-player games a cap below refresh with RTSS Front Edge Sync is his choice (see video 256 for measured limiter latency).
- No monitor requirement is stated.
