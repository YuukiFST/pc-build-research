# 258 · Hardware Accent: 120 FPS with 120 FPS 1% lows, too good to be true?

- **Channel:** Hardware Accent
- **Title:** 120 FPS With 120 FPS 1% Lows… Too Good To Be True?
- **URL:** https://www.youtube.com/watch?v=5vXedjxa99U
- **Date:** 2026-03-06 (21 min)
- **Transcript:** `sources/transcripts/20260306_120-fps-with-120-fps-1-lows-too-good-to-be-true_5vXedjxa99U/`
- **Captions:** auto-generated (`en-orig`). "A since"/"asyncs" is RTSS Async; "front edge"/"front scenes" is RTSS Front Edge Sync; "Cas OS" is CachyOS; "Neo 3"/"Nioh free" is Nioh 3; "Frame Cap X" is CapFrameX; "go overlay" is likely GOverlay.
- **Sponsor:** none spoken.
- Related: video 259 (posted the next day); follow-ups in videos 253 and 254; videos 241 and 242 are related Hardware Accent videos.

## Test setup

| Item | Value |
|---|---|
| Planned test | Resident Evil (which title is not spoken), Windows vs Linux (CachyOS) |
| GPU | 24 GB card that "cannot do ray tracing" (model not spoken); ray tracing off |
| Windows tool | MSI Afterburner + RTSS at defaults, 120 FPS cap, recording hotkey Shift+F4 (not default) |
| Linux tool | MangoHud (GOverlay works the same), cap with an early or late point |
| Third-party evidence | Everything OLED (clip), Hardware Unboxed Discord users, Battle Nonsense latency test |

## Results

### Earlier "perfect" results he revisits

| Game | Result | Note |
|---|---|---|
| Cyberpunk 2077 | 120 FPS with 120 FPS 1% and 0.1% lows | earlier video |
| Nioh 3 | perfect 60 FPS | earlier video; runs worse on Linux |
| Counter-Strike 2 | 300 FPS | Windows and Linux |
| Resident Evil | 0.1% low screenshot (value on screen only) | without OBS and browser tabs |

- OBS is "the number one killer of 1% lows", Chrome the second.
- A cap trades some top-end and average FPS for higher 1% lows; cap below the normal average.

### Resident Evil, Windows vs CachyOS

| OS | Result |
|---|---|
| CachyOS | winner, "a huge win for Linux" (FPS on screen only) |
| Windows | "performs exceptionally well" (FPS on screen only) |

- Run-to-run variance: about 10 FPS between runs.
- Nioh 3 was the opposite: better on Windows.

### RTSS limiter vs calculation point (Hardware Unboxed Discord chart, Counter-Strike 2)

| RTSS limiter | Measured at frame start | Measured at frame presentation |
|---|---|---|
| Async (default) | perfect | not perfect |
| Front Edge Sync | close to perfect | "absolute perfection" |

- Front Edge Sync had the tightest pacing in the chart. A frame that comes too fast leaves a gap after it; a slow frame followed by an on-time one bunches them; both are jitter.

### Monitor VRR refresh readout

| Source | RTSS limiter | Cap | Monitor refresh |
|---|---|---|---|
| Viewer clip, with frame generation | Async | 58 FPS (doubled by frame generation) | jumps a lot, while the RTSS graph looks almost stable |
| Viewer clip, with frame generation | Front Edge Sync | 58 FPS | 1 Hz up and down |
| His clip | Async, frame start (defaults) | 100 FPS (RTSS reads "100 100 100") | not stable |

- Caps are imprecise and let some frames through early; that is why the general advice is to cap a few FPS below the refresh (e.g. not at 144 on a 144 Hz VRR monitor).

### Latency (Battle Nonsense, robot-hand test)

| Setting | Latency |
|---|---|
| No cap, 300 FPS above refresh (tearing, bad pacing) | on screen only |
| Cap a little under refresh, VRR on | on screen only |
| RTSS cap added | +4 ms |
| V-Sync | adds "quite a lot" (not spoken) |

- Even click-to-photon tests with physical tools depend on the method (a video he links).

### VRAM readouts

| Readout | Value |
|---|---|
| His GPU | 24 GB; one readout shows 23 GB |
| Example | 7.4 GB used can already be VRAM-limited (Windows uses VRAM too) |
| RTX 4090 (24 GB) example | readout of 25 GB (draws from shared memory) |

- Every overlay shows a different VRAM number; none tells how much a game needs. Only an 8 GB vs 16 GB version of the same GPU answers it.
- Allocated VRAM is not empty: it holds data ready for quick access, to cut stutter and CPU load.

## Creator's conclusions

- RTSS numbers are not a lie, but the default frame-start calculation point measures on the CPU side, far from the screen; frame presentation is more accurate, though still not the screen.
- Steam overlay matches the screen better than RTSS at defaults; he apologises for calling it a toy.
- Front Edge Sync gets close to the screen's pacing; an RTSS cap costs only about 4 ms (Battle Nonsense).
- CapFrameX (PresentMon numbers, RTSS graph) and Special K give different averages and 1% lows from RTSS.
- Check the monitor's refresh readout and how the game feels over overlay numbers. Linux often feels smoother with worse-looking numbers.

## Relevance to the build

- Radeon + FreeSync: RTSS Front Edge Sync, a few FPS under the refresh, FreeSync on; about +4 ms of latency (Battle Nonsense, via this video). Async looks perfect in RTSS but paces worse on the monitor.
- For RTSS measurements, set the calculation point to frame presentation; frame-start 1% lows under an RTSS cap at frame start are self-fulfilling.
- Monitor: an OSD refresh-rate counter helps verify VRR pacing (inference: a feature to look for when the monitor is picked).
- VRAM overlays do not show need; 12 GB vs 16 GB questions (RX 9070 GRE vs RX 9060 XT/9070 XT) need same-GPU comparisons from other notes.
