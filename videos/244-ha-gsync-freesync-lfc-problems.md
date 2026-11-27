# 244 · Hardware Accent: G-Sync and FreeSync, the problems nobody talks about

- **Channel:** Hardware Accent
- **Title:** G-Sync & FreeSync: The Problems Nobody Talks About
- **URL:** https://www.youtube.com/watch?v=kfCP0ANSkj8
- **Date:** 2026-10-11 (17 min)
- **Transcript:** `sources/transcripts/20261011_g-sync-freesync-the-problems-nobody-talks-about_kfCP0ANSkj8/`, YouTube's automatic captions, first pasted by the user from the transcript panel on 2026-11-27 (the download script hit HTTP 429), then read with the panel script (`scripts/yt_panel_transcript.py`) on 2026-11-27; the script's text matches the paste and adds only the end-screen cues.
- **Note on the pasted text:** the panel's first chapter is titled "The VRR Problem Nobody Talks About", close to video 251's title. The length matches this video (17:16 on YouTube, the text ends at 17:10) and not video 251 (24:22), and the text names Framepacer, which the channel covered from August 2026 (video 249). The text is recorded under this ID. The panel script, run on this video ID, returns the same text, which confirms the attribution.
- **Captions:** automatic. "AM deep" is "AMD dip"; "Radon chill" is Radeon Chill; "cino" is the creator's slang for himself.
- Related notes: video 251 (the same LFC test on the same screen, two months earlier), videos 245, 255.

## Test setup

| Item | Value |
|---|---|
| Games | Cyberpunk 2077 at 4K (barely 106 FPS), The Witcher 3 at 4K upscaled (fixed case) |
| System | "full AMD setup"; parts not named |
| Display | 4K 120 Hz screen, VRR range 48-120 Hz |
| Tools | RTSS through MSI Afterburner (Front Edge Sync); Special K's refresh readout |
| Platform | Windows; the broken-VRR example was on Linux ("supposed to behave the same") |

## Checks before tuning

- Windows display settings, advanced display: variable refresh rate must read as supported.
- Windows often sets the monitor to 60 Hz; set the maximum refresh rate.
- Many monitors label their refresh readout "FPS"; it is Hz and often differs from the real FPS.

## LFC on a 48-120 Hz screen (Special K readout, Cyberpunk 2077)

| FPS cap | Refresh shown | Note |
|---|---|---|
| uncapped menu, about 700 FPS | 120 Hz | the screen shows only 120 |
| 100 | 100 Hz | expected |
| 60 | 60 Hz | expected |
| 30 | 90 Hz | outside the range, LFC triples |
| 10 | about 80 Hz, "a little bit broken" | LFC |
| 50 | 100 Hz | **inside** the range, LFC still doubles |
| 53 | not spoken ("interesting") | — |
| 55 | not 110 Hz this time; "kind of random" | — |
| 60 again | 60 Hz | — |

- LFC cannot be disabled on PC, as far as he knows. It follows an algorithm and can jump a stable 60 FPS to 120 or 180 Hz.
- Higher-refresh monitors make it worse: on a 480 Hz monitor the jumps happen at much higher FPS, and "super high-end OLEDs, 480 Hz OLEDs" show it most.
- PlayStation 5 disables LFC: 40 FPS needs a 120 Hz mode, and it refuses 40 FPS on a 60 Hz screen. He agrees with Sony: LFC does "mostly bad and very little good".

## Other results

| Case | Result |
|---|---|
| RTSS Front Edge Sync, 100 FPS (slightly under the GPU limit), 4K | 100 FPS with no "AMD dip" on mouse flicks; refresh near 100 Hz |
| Front Edge Sync, 120 FPS | "perfect 120 FPS", refresh "not super perfect" |
| AMD FRTC (frame rate target control) | better refresh numbers, at latency "very close to V-Sync" |
| Viewers' results | refresh holding 120, 100 and 60 Hz almost exactly, with a one-FPS blink |
| Linux, 60 FPS, flat frame-time graph | refresh readout at 98 Hz and then wild swings in The Witcher 3; he fixed it (fix not spoken) and got a stable 100 FPS |

## Fixes in his order

1. Try good limiters: RTSS Front Edge Sync (easier through MSI Afterburner, which applies settings for it), Special K's three limiters, Framepacer (rejected by every anti-cheat, even mostly single-player games), Radeon Chill with both values equal, AMD FRTC (global only, one value, "the strongest limiter I know", almost as heavy as V-Sync).
2. Lower the monitor's maximum refresh rate so LFC has less room: for a 60 FPS target, set 100 Hz or 75 Hz.
3. Last resort: turn VRR off. On a monitor of 300 Hz or more this costs little.

- Special K and other third-party tools: single-player only (anti-cheat), and do not run RTSS or Afterburner alongside Special K.

## Relevance to the build

- LFC can engage **inside** the VRR range near its floor: 50 FPS gave 100 Hz on a 48 Hz floor. With FreeSync, keep the FPS target well above the floor (60 FPS held 60 Hz here); see [display-and-settings.md](../analysis/display-and-settings.md).
- Monitor choice: higher refresh widens the room for LFC jumps. The 48-280 Hz MO27Q28G (video 302) is a candidate where this matters; a test of its LFC behaviour is still missing (open item).
- Video 251 records the same test with slightly different readings; both agree that LFC behaviour is unstable near 50-55 FPS.
