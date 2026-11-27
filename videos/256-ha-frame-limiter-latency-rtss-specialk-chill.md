# 256 · Hardware Accent: frame limiter latency (RTSS vs Special K vs Radeon Chill)

- **Channel:** Hardware Accent
- **Title:** Which Frame Limiter Has the Lowest Latency? RTSS vs Special K vs Radeon Chill
- **URL:** https://www.youtube.com/watch?v=nVDTLnLigd4
- **Date:** 2026-04-24 (18 min)
- **Transcript:** `sources/transcripts/20260424_which-frame-limiter-has-the-lowest-latency-rtss-vs_nVDTLnLigd4/`
- **Captions:** auto-generated (`en-orig`). "async" is RTSS's Async limiter; "lower 216" reads as "lower to 116"; "cap 220 FPS" and "lock 220 FPS" read as "cap/lock to 120 FPS" (he says 120 FPS and uncapped behave the same); "Cas OS" is CachyOS; "Battle(non)sense" is the Battle(non)sense channel. These readings are inferred from context.
- **Sponsor:** none spoken.
- Related Hardware Accent limiter and frame-pacing notes: videos 246, 247, 248, 249, 257, 260.

## Test setup

| Item | Value |
|---|---|
| GPU | AMD Radeon RX 7900 XTX (CPU not named here; video 260 names a 7800X3D) |
| Game | Resident Evil 9 (Requiem), 1080p, about 300 FPS average uncapped |
| Display | 120 Hz, FreeSync (VRR) on unless stated |
| Latency tool | OSRTT end-to-end latency tester (`osrtt.com`), handmade; sensor on the screen, simulated small mouse move right, no mouse modification |
| Runs | 50 tests per configuration, one every half second; 150 tests in total for the first comparison set |
| Overlay | MSI Afterburner + RTSS; Shift+F4 "begin recording" hotkey resets the 1% low counters and graph |
| Example guide cap | 74 FPS in RTSS (below refresh and below the game's average) |

- Each result has three numbers (minimum, average, maximum latency). At 120 Hz the refresh window is about 8 ms, and an unsynchronised frame lands at a random point in it, so latency spreads between a best and a worst case.
- **The latency values in ms are on screen charts; the captions speak only a few of them (below).** The full chart values are not in the transcript.

## Limiters tested

| Tool | Limiter modes tested |
|---|---|
| RTSS | Async (default), Front edge sync, Back edge sync, Nvidia Reflex (works on AMD too) |
| Special K | Low latency (default, VRR-optimized), Normal, Latent Sync (for no V-Sync, no VRR) |
| AMD Adrenalin | Radeon Chill (two values: camera moving, camera still), with and without V-Sync |
| In-game | game limiter, game V-Sync |

## Spoken results

| Comparison | Spoken result |
|---|---|
| 30 FPS at 30 Hz vs uncapped (about 300 FPS) at 120 Hz | 30/30 slowest, uncapped fastest (sanity check) |
| 30 FPS at 30 Hz vs 30 FPS at 120 Hz | 30 Hz "horrendous", 120 Hz "still pretty bad, but way better" |
| 60 FPS at 60 Hz vs 60 FPS at 120 Hz | 120 Hz average much better, maximum not much better, minimum about 1 ms |
| Uncapped about 300 FPS at 120 Hz, no sync | lowest latency, but heavy screen tearing |
| VRR + RTSS Async at 116 FPS | slightly more latency than uncapped, no tearing |
| V-Sync at max refresh (uncapped or 120 FPS cap + V-Sync) | "pretty much... exactly triple" the latency; menu mouse feels "underwater" |
| V-Sync with a 60 FPS cap (below refresh) | latency low, V-Sync adds "nothing" below max refresh |
| 60 FPS in-game limit, no VRR | per-click latency spreads from 1 ms to 33 ms |
| 60 FPS in-game limit + VRR (FreeSync) | adds some latency but more consistent; highest value slightly lower (he allows it may be test error) |
| 60 FPS + VRR + RTSS Async | adds more latency again |

### All limiters at 116 FPS with VRR on 120 Hz

| Limiter | Spoken latency or ranking |
|---|---|
| VRR only (in-game cap) | 20 ms (spoken as "25 comparing to 20") |
| RTSS Async | 25 ms, "adds a little bit" |
| RTSS Front edge sync | more than Async ("probably the strongest" for 1% lows) |
| RTSS Back edge sync | value on screen only; he does not like it |
| RTSS Nvidia Reflex | "one of the fastest" |
| Radeon Chill with V-Sync | same as Chill without V-Sync |
| Radeon Chill without V-Sync | same as Chill with V-Sync |
| Special K Normal | "as heavy as front edge" |
| Special K Low latency (VRR-optimized) | "very similar to Async" |
| Special K Latent Sync | behaves like in-game limiters; the only one with a minimum latency "so low" |
| V-Sync at max FPS (120 cap or uncapped) | "massive, insane latency" |

- V-Sync combined with FreeSync/VRR adds no latency below max refresh (Chill with and without V-Sync identical).

## Linux settings (no latency test, the tool does not run on Linux)

| Tool | Setting |
|---|---|
| Goverlay (CachyOS) | MangoHud launch option; FPS limit with offset -4; method "early" (stabilizes 1% lows); adaptive sync automatic in KDE |
| MangoJuice (SteamOS, Bazzite) | limiter "early", e.g. 120 (he says 120 is wrong on his 120 Hz screen, for show only) |
| Game Mode (SteamOS, Bazzite) | FPS cap just below max (e.g. 60 or 100) plus VRR on |

## Creator's conclusions

- The flat frame-time graph from RTSS is not free: capping below refresh and below the average costs some latency, but less than V-Sync at max refresh.
- To remove tearing without V-Sync at the cap: VRR plus a limiter a few FPS below refresh (116 on 120 Hz). Plain V-Sync at max refresh is the worst case.
- V-Sync is "extremely heavy at max refresh rate and almost free below" it, against common belief (credited to his Discord and the Techless channel).
- Treat 1% low numbers "with a huge grain of salt": they drop on every loading screen or door, and each app (and Special K's three options) calculates them differently. Watch the frame-time graph and the improvement instead.
- Monitor "1 ms" claims mean little when one 120 Hz refresh is about 8 ms.
- On Linux the "early" MangoHud limiter feels at least as good, though he could not measure it.

## Relevance to the build

- For a Radeon + FreeSync monitor: enable FreeSync, cap a few FPS under refresh (he uses 116 on 120 Hz). RTSS Async cost about 5 ms over VRR alone (25 vs 20 ms); Radeon Chill and Special K Low latency sit near Async (values on screen only for Chill).
  V-Sync on top of FreeSync costs nothing as long as the cap keeps FPS below refresh; V-Sync hitting max refresh roughly triples latency.
- No monitor is picked yet: the method needs a VRR (FreeSync) range that covers the capped FPS; the 30 Hz vs 120 Hz results favour a high-refresh panel even at low FPS.
- 1% lows in other notes depend on the tool, the limiter and when the counter was reset; compare them only within one video (see also videos 246-249 when written).
- Single game, single GPU, 50 samples per point; latency values beyond the few spoken ones are on screen only and are not recorded here.
