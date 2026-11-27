# 328 · Battle(non)sense: setting up a G-Sync compatible monitor

- **Channel:** Battle(non)sense
- **Title:** Get The Most Out Of Your G-Sync Monitor
- **URL:** https://www.youtube.com/watch?v=YR0vNs0ZdWI
- **Date:** 2020-08-19 (7 min). **Old video:** a 2020 Nvidia control panel walkthrough; no driver version is spoken.
- **Transcript:** `sources/transcripts/20200819_get-the-most-out-of-your-g-sync-monitor_YR0vNs0ZdWI/`
- **Captions:** `en-orig`, automatic. The sentence on the limiter reads "a maximum refresh rate of hertz": the auto-captions cut the number; the monitor's range, spoken earlier, ends at 240 Hz.
- **Sponsor:** ASUS (the monitor's maker).
- A setup guide with no measurements in this video; the limiter offsets come from his earlier input-delay tests (videos 329, 334).
  Related: videos 332 (optimum on caps, Reflex and G-Sync), 333 (refresh rate and latency spread), 246 and 256 (limiter latency on a Radeon).

## Test setup

| Item | Value |
|---|---|
| Monitor | ASUS XG258Q, G-Sync compatible (Adaptive-Sync) |
| VRR range | 48-240 Hz over DisplayPort; 48-240 Hz over HDMI only with HDMI 2.0 card and cable, otherwise 48-120 Hz |
| GPU, driver | Nvidia; model and driver version not spoken |
| Measurements | none in this video |

## Settings he recommends

| Step | Setting |
|---|---|
| Cable | DisplayPort, for the full 48-240 Hz range |
| Monitor OSD | Adaptive-Sync on |
| Driver | latest, since Nvidia keeps adding G-Sync compatible displays |
| Nvidia control panel | G-Sync on; highest refresh rate under Change resolution; "Preferred refresh rate" = Highest available (global) |
| 4K, ultrawide or HDR monitors | the top refresh rate may drop RGB or 10-bit colour; desktop can run lower, games higher |
| Limiter | keep FPS inside the VRR range; prefer the in-game limiter (usually lowest input delay), else RTSS or the driver's Max Frame Rate; one limiter only, never several at once |
| Limiter offset | at least 4 FPS under the maximum refresh |
| Game display mode | full screen / exclusive full screen (helps frame rate and input delay); highest refresh rate in the game's menu |
| V-Sync | on, in the game rather than the control panel, to remove tearing near the bottom edge; with the cap under the maximum it does not add input delay |
| Optional | Low Latency Mode = Ultra when the GPU is maxed out; or per game, cap at the FPS the PC can always hold |

## Numbers spoken

| Item | Value |
|---|---|
| VRR range, XG258Q | 48-240 Hz (48-120 Hz over HDMI below 2.0) |
| Cap on the 240 Hz XG258Q | 236 FPS |
| Cap on a 144 Hz monitor | 140 FPS |
| Offset | at least 4 frames under the maximum refresh rate |

## Creator's conclusions

- The frame rate must stay inside the VRR range for G-Sync to work; a limiter does that.
- G-Sync plus in-game V-Sync plus a cap at least 4 FPS under the maximum removes tearing at any frame rate inside the range, without extra input delay.
- A per-game cap at a frame rate the PC always holds gives consistent, predictable input delay and smoother play.

## Relevance to the build

- The builds use Radeon GPUs and FreeSync monitors; the equivalent recipe there is FreeSync on, one limiter a few FPS under the maximum refresh, and V-Sync on as a tear guard. This mapping is inference, not tested in this video.
  It agrees with the cap rule already in `analysis/display-and-settings.md` (videos 254, 255, 256).
- His offset (at least 4 FPS) is larger than optimum's 1-2 FPS (video 332) and his own 2017 "at least two frames" (video 329); none of the three measures the offset itself.
- Low Latency Mode Ultra is Nvidia-only; Radeon's Anti-Lag is the analogue (inference).
