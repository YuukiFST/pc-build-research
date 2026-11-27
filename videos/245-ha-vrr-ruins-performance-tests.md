# 245 · Hardware Accent: VRR instability under an FPS limiter (Bazzite vs other Linux distros)

- **Channel:** Hardware Accent
- **Title:** Performance Tests Don't Matter If Your VRR Is Doing This
- **URL:** https://www.youtube.com/watch?v=SVAJgIRBv0U
- **Date:** 2026-10-04 (19 min)
- **Transcript:** `sources/transcripts/20261004_performance-tests-don-t-matter-if-your-vrr-is-doin_SVAJgIRBv0U/`
- **Captions:** auto-generated (`en-orig`). "Basite"/"Bazite" is Bazzite, "Cashios"/"Kashi" is CachyOS, "Mango Hut"/"Mango had" is MangoHud, "Go Verle" is GOverlay, "Witcher 4" is The Witcher 3 (he finished it on PS4 and picks between classic and next-gen versions), "statuters"/"starters" are stutters, "NT sync" is NTsync.
- **Sponsor:** none spoken.
- Started as a Bazzite review; the second half is a VRR stability finding he cannot explain. Includes a song about capping FPS (no data).
- Related: video 255 (VRR basics, same channel), 252 (stutter causes, same channel), 250 (frame time vs frame rate); VRR notes 243, 244 and 251.

## Test setup

| Item | Value |
|---|---|
| GPU | AMD (model not named) |
| Display | Samsung TV (dual-TV setup), VRR range 48-120 Hz in the Dead Space test; HDMI 2.1 |
| OS | Bazzite 44 (KDE desktop mode) vs CachyOS and other distros; Windows for comparison |
| Limiter (Linux) | MangoHud, set through MangoJuice; "early" vs "late" modes |
| Tools (Windows) | CapFrameX (built on Intel PresentMon) for the frame time graph; RTSS for the cap |
| Games | Counter-Strike (Linux native build), The Witcher 3 (next-gen), Dead Space (remake) |

## HDMI 2.1 output on Linux

| Distro | Mode shown | Real output per his TV |
|---|---|---|
| CachyOS (no converter) | 4K 120 Hz VRR, RGB full, HDR | 4:2:0 chroma subsampling, 8-bit (should be 10-bit) |
| Bazzite 44 (after enabling its HDMI 2.1 toggle) | 4K 144 Hz, full RGB, HDR | works as it should |

## Performance results

| Game | Setting | Linux | Windows |
|---|---|---|---|
| Counter-Strike, latency test map (black room) | 4:3, very low resolution, competitive settings | "more than 1,000" FPS | captioned "more,500" FPS (captions cut the number; higher than Linux) |
| Counter-Strike, main menu | same | worse than Windows (no number) | better |
| The Witcher 3 next-gen, 4K optimized settings, 100 FPS limiter | — | 1% to 5% better than Windows, by settings and resolution | — |
| Dead Space, traversal corridor | — | first launch about 0 FPS with CPU at 100% (shader compile-like), then fewer traversal stutters the longer he plays | the same stutters on every pass ("10 times") |

- Linux distros against each other: about 2 FPS, "like 1%", within margin of error; CachyOS a "very tiny bit faster".
- The Witcher 3 ray tracing preset does nothing on his AMD GPU under Linux: same performance as without.
- The Steam overlay and the MangoHud overlay show different FPS; per him, Steam measures "very early before any other limiter".
- MangoHud's counters, like MSI Afterburner's defaults, "get stuck" unless reset often.

## VRR stability under the limiter (Dead Space, 60 FPS cap, 48-120 Hz range)

| Distro | Limiter | Refresh rate behaviour | Feel |
|---|---|---|---|
| Bazzite | late, 60 FPS | stable, about 2 Hz variation | good |
| Bazzite | early, 60 FPS | reads 91 Hz at 60 FPS; swings the full 48-120 Hz range within 1 second | "quite bad", not smooth |
| Another distro (not named on audio) | early, 60 FPS | "way more stable", a few Hz of variation | normal |

- His usual pick is the early limiter: better frame time numbers and usually the more stable VRR. Here the late limiter gave the better VRR.
- He suspects a sync option difference (NTsync) but does not know the cause.
- The frame time numbers did not show the problem; only the TV's refresh readout did.

## Creator's conclusions

- A perfect frame time graph does not guarantee a smooth result: check whether the display's VRR refresh rate is stable too.
- Cap FPS in single-player games: it raises 1% lows and flattens the frame time graph. Set the cap a little under what the PC sustains.
- Test early vs late limiter per game and per PC; with a VRR display, judge by refresh rate stability, not only by the numbers.
- 60 FPS (half of a 120 Hz display) should be "extremely stable" for VRR.
- Gaming distros perform about the same; pick any.
- He prefers VRR over V-Sync or fixed refresh rate on his TVs.

## Relevance to the build

- Judge the user's FreeSync setup by the monitor's live refresh readout (OSD) as well as by frame time graphs: a flat PresentMon graph can hide VRR swings. Most FreeSync monitors can show the live refresh rate in the OSD (general knowledge).
- The build runs Windows; the early/late finding is on Linux MangoHud and one game, so it is a warning, not a setting to copy. RTSS offers a similar choice on Windows (front edge / back edge sync, general knowledge, not tested here).
- 1% lows in other notes come from the game's frame time path (PresentMon and similar); they say nothing about what the display did with VRR.
