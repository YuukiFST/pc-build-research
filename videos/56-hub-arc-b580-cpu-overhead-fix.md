# 56 · Hardware Unboxed: Arc B580 CPU overhead revisit, driver 7028 fix

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Huge Arc B580 News! Intel Fixes CPU Overhead Problem
- **URL:** https://www.youtube.com/watch?v=gfqGqj2bFj8
- **Date:** 2025-09-30
- **Transcript:** `sources/transcripts/20250930_huge-arc-b580-news-intel-fixes-cpu-overhead-proble_gfqGqj2bFj8/` (auto-captions, `en-orig`)

## Context and caption notes

- Third Hardware Unboxed look at the Arc B580 CPU overhead problem. HUB first raised it 9 months before this video. Intel confirmed it publicly 5 months before, and HUB's previous revisit (also 5 months before) found nothing had changed.
- The auto-captions mangle names: "9060 XT" appears as "960 XT", "96 XT" or "9600 XT"; "Ryzen 5 5600" as "Ryzen 55600"; "Arc" as "Ark". The context fixes them.
- **The narration gives few absolute FPS figures.** Most results are spoken only as percentages; the charts are not in the captions. Cells with no spoken number say "not stated".
- **Resolution is not stated in the captions.** Steve says the margin "might have come down" had he tested at 1440p with upscaling, which implies the main data is 1080p (inference, not stated).
- Driver versions are spoken only as "7026" and "7028". The full Intel version string is not in the captions (Intel uses the `32.0.101.xxxx` format; general knowledge).
- The video has no temperature, power or noise data.

## Test setup

| Item | Detail |
|---|---|
| GPU under test | Intel Arc B580 (12 GB) |
| Reference GPU | Radeon RX 9060 XT 8 GB, used as a "measuring stick" to tell CPU-limited from GPU-limited results, not as a head-to-head |
| CPUs | Ryzen 7 9800X3D, Ryzen 5 5600, Ryzen 5 2600 |
| Games | 10: Rainbow Six Siege, Horizon Zero Dawn Remastered, Kingdom Come: Deliverance 2, Space Marine 2 (medium settings), Borderlands 4, Spider-Man 2, Marvel Rivals, Dying Light: The Beast, Cyberpunk 2077 Phantom Liberty, Spider-Man Remastered (very high preset) |
| Driver sweep | 7 Arc drivers from mid-2025, on the 9800X3D and the 5600 |

## Prices (US$, US market, late September 2025)

| GPU | Price | Note |
|---|---|---|
| Arc B580 | 250 | Hit MSRP; "fairly reliably" available at that price after almost a year |
| Arc B570 | not stated | Also at MSRP and mostly in stock |
| RX 9060 XT 8 GB | 270 (as low as) | 8% premium over the B580 |
| RX 9060 XT 8 GB at 300 | 300 | 20% more than the B580; at that price Steve would lean to the B580 |
| RTX 5060 | 300 | Better than the 5050, costs more |
| RTX 5050 | not stated | Called "complete garbage" |

## Per-game results

"Overhead" = how far the B580 falls short of where it should be when the result is CPU-limited (Steve's reading, using the 9060 XT as the CPU-limit reference).

| Game | 9800X3D | Ryzen 5 5600 | Ryzen 5 2600 | Overhead verdict |
|---|---|---|---|---|
| Rainbow Six Siege | 9060 XT 30% faster; B580 same relative standing as with the 5600 | B580 28% slower than 9060 XT (same relative standing as with the 9800X3D) | B580 18% slower than 9060 XT; should match it, since the result is CPU-limited | None at 5600 or above; present at 2600 |
| Horizon Zero Dawn Remastered | B580 126 FPS avg, 14% slower than 9060 XT; 1% lows 22% slower | 9060 XT 125 FPS (CPU-limited, Steve calls it "a bit of an assumption"); B580 99 FPS, a 21% hit vs the 9800X3D | 9060 XT 80 FPS; B580 almost 20% slower | **About 20% at both 5600 and 2600** |
| Kingdom Come: Deliverance 2 | Similar standing; 9060 XT about 25% faster | Same as 9800X3D | Similar margins | None (tested near the start of the game) |
| Space Marine 2 (medium) | B580 about 60 FPS (its GPU limit) | B580 about 60 FPS | 9060 XT 52 FPS; B580 21% below that | None at 5600; 21% at 2600 |
| Borderlands 4 | B580 89 FPS | B580 87 FPS | B580 54 FPS; 9060 XT 81 FPS | None at 5600; about 33% at 2600 |
| Spider-Man 2 | B580 64 FPS | B580 60 FPS, "noticeable hit" to 1% lows (number not stated) | B580 44 FPS, almost 40% slower than 9060 XT; should be at least 60 FPS | Small at 5600 (avg 6% lower, lows hit); about 40% at 2600 |
| Marvel Rivals | Similar to 5600 | Similar to 9800X3D | B580 9% slower than 9060 XT; should be even | None at 5600; 9% at 2600 |
| Dying Light: The Beast | Very similar across all three CPUs | Very similar | Slightly more drop-off, "minor" (number not stated) | None |
| Cyberpunk 2077 Phantom Liberty | not stated | Steve was "shocked": the B580 previously struggled on the 5600 (ultra, high crowd density); now improved (numbers not stated) | not stated | Improved; Intel confirms optimizations appear to target Cyberpunk |
| Spider-Man Remastered (very high) | not stated | B580 now matches the 9060 XT | About 30% overhead hit | **Fixed at 5600 by driver 7028**; still present at 2600 |

## Spider-Man Remastered: before vs after

The captions do not name the game in this passage; Steve later says Intel's fix covers "Marvel Spider-Man Remastered", which matches the recap.

| Data point | Old result (HUB, about 5 months earlier, high preset) | New result (very high preset) |
|---|---|---|
| B580 vs RTX 4060, 9800X3D | B580 13% faster | not retested |
| B580 vs RTX 4060, Ryzen 5 5600 | B580 27% slower | B580 matches the 9060 XT on the 5600, at higher settings |

## Driver sweep (game: Spider-Man Remastered by context; not named in this passage)

| CPU | Drivers | B580 avg FPS | 9060 XT avg FPS | Note |
|---|---|---|---|---|
| 9800X3D | 7 versions, mid-2025 | same or very similar on all | not stated | No driver effect when not CPU-limited |
| Ryzen 5 5600 | 4 versions, July-August 2025 (up to 7026) | 87 | 117 | 26% overhead hit |
| Ryzen 5 5600 | Latest driver (change traced to **7028**) | 118 | 117 | +36% from the driver alone; matches the 9060 XT |

| Driver | Release |
|---|---|
| 7026 | Late August 2025 |
| 7028 | Late August 2025, 4 days after 7026; first driver with the game-specific optimizations for older CPUs (confirmed by Steve's Intel Arc contact) |

## 10-game average: RX 9060 XT 8 GB lead over the Arc B580

| CPU | 9060 XT 8 GB lead |
|---|---|
| Ryzen 7 9800X3D | +34% |
| Ryzen 5 5600 | +30% |
| Ryzen 5 2600 | +27% (Steve attributes the 2600 gap "entirely" to the overhead issue) |
| Estimate at 1440p with upscaling (not tested) | at least +20% |

## Creator's conclusions

- Intel's game-specific optimizations, first in driver 7028, are the first evidence that the overhead can be mitigated. Intel's contact said the Arc team targeted games HUB had flagged (Spider-Man Remastered, apparently Cyberpunk 2077).
- The overhead is "by no means completely solved". It is still likely a hardware design issue. In optimized games it is "pretty much problem solved" for most gamers, a non-issue even on an entry-level Ryzen 5 5600.
- With very old CPUs like the Ryzen 5 2600, the 9060 XT or RTX 5060 still give a much better experience; overhead of 20-40% remains in several games.
- The Arc driver team's activity makes Steve more confident recommending the B580 than ever before.
- 8 GB GPUs were a real problem for budget gamers in 2025; the B580's 12 GB is "enough to stay out of trouble even at 1440p".
- B580 at US$250 vs 9060 XT 8 GB at US$270: the 9060 XT is about 30% faster for about 8% more, "a performance tier above", so VRAM matters less. If the gap were about 10%, VRAM would weigh more. If the 9060 XT 8 GB reaches US$300, Steve would lean to the B580. He calls the choice "difficult" and promises a wider comparison at more resolutions.

## Relevance to the build

- The repo's builds use a Ryzen 5 7500F / 7600 (an X3D optional for high refresh, AM4 5700X3D as the alternative), all at or above the 5600 tier. **At the 5600 tier, the overhead is gone in 8 of 10 games tested here.** The exceptions at the 5600: Horizon Zero Dawn Remastered (21% hit) and Spider-Man 2 (60 vs 64 FPS, 1% lows hit). A 7500F/7600 is faster than the 5600, so the real hit should be smaller (inference; only the 5600, 2600 and 9800X3D were tested).
- The fix is per game, not general. Games Intel has not optimized can still show the overhead. Keep any B580 on driver 7028 or newer.
- Even with the fix, the 9060 XT 8 GB averaged 30-34% faster at the likely 1080p settings, for an 8% price premium in the US. For pure 1080p value the 9060 XT 8 GB leads; the B580's argument is 12 GB of VRAM for 1440p.
- Prices are US$, September 2025. Check B580 and 9060 XT 8 GB prices in Brazil before deciding.
- No thermal or power data; the 40°C ambient check needs another source.
