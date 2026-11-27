# 255 · Hardware Accent: why 120 FPS looks great on 144 Hz (VRR basics)

- **Channel:** Hardware Accent
- **Title:** Why 120 FPS Looks Great on 144Hz (The Power of VRR)
- **URL:** https://www.youtube.com/watch?v=cPxLVW4PDCs
- **Date:** 2026-05-14 (5 min)
- **Transcript:** `sources/transcripts/20260514_why-120-fps-looks-great-on-144hz-the-power-of-vrr_cPxLVW4PDCs/`
- **Captions:** `en` per the transcript header.
- **Sponsor:** none spoken.
- Related: video 245 (VRR swinging under a limiter, same channel), 252 (VRR as a stutter cause), 250 (capping); VRR notes 243, 244 and 251.

## Test setup

| Item | Value |
|---|---|
| Display 1 | 4K 120 Hz, FreeSync range 48-120 Hz |
| Display 2 | TV with a 144 Hz range; his Samsung and Hisense TVs both report "VRR FreeSync Premium" |
| Limiter | Special K |
| Game | Pragmata |
| Readout | the display's own refresh rate readout |

## Without VRR (fixed 120 Hz)

| FPS cap | Result |
|---|---|
| 30, 40, 60, 120 | good: divides 120 evenly (40 × 3 = 120) |
| 50, 77 | bad: refresh stays 120 Hz, uneven pacing |

## With VRR (48-120 Hz range)

| FPS | Refresh rate |
|---|---|
| 100 | 100 Hz |
| 88 | 88 Hz |
| 77 | works fine |
| 30 (below the range) | 90 Hz: frames multiplied, VRR keeps working, better input lag than 30 Hz; it does not go to 120 Hz |
| 60 dropping to 55 | the display follows and hides the drop; without VRR it is felt as stutter |

## Cap at the top of the range

| Setting | Observed |
|---|---|
| 120 FPS limit, FreeSync, 144 Hz TV | the TV readout often goes above 120 Hz |
| Display with a 120 Hz maximum | cap a few FPS under it: captioned "100, I don't know, 14" (likely 114; captions unclear) |

- At the maximum refresh rate the refresh bounces up and down and is out of range "half of the time": tearing and bad frame pacing.
- He questions how accurate the readout is when the TV disagrees with the set cap.

## Creator's conclusions

- For the best 120 FPS gaming, use a display of at least 144 Hz, so a 120 FPS cap sits inside the VRR range with room to spare.
- With VRR, cap a few FPS under the maximum refresh rate.
- Without VRR, use an FPS that divides the refresh rate.
- Keep VRR on for single-player games; for fast competitive shooters running above the maximum refresh rate, maybe off.
- VRR and FreeSync are the same family of technology.

## Relevance to the build

- Monitor requirement (no monitor is picked yet): a FreeSync range starting at 48 Hz or lower, with frame multiplication (LFC) below it, and a maximum refresh rate above the FPS target.
  FreeSync Premium certification requires LFC and at least 120 Hz at 1080p (general knowledge).
- For a Radeon at 1080p/1440p, a 144 Hz or faster FreeSync Premium monitor lets a 120 FPS single-player cap sit inside the range (inference from this video).
- Cap a few FPS below the maximum refresh rate whenever the FPS can exceed it.
