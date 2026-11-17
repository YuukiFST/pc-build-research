# 52 · Gamers Nexus: Intel Arc B580 review vs RTX 4060 and RX 7600

- **Channel:** Gamers Nexus (Steve Burke)
- **Title:** Intel Arc B580 'Battlemage' GPU Review & Benchmarks vs. NVIDIA RTX 4060, AMD RX 7600, & More
- **URL:** https://www.youtube.com/watch?v=JjdCkSsLYLk
- **Date:** 2024-12-12
- **Transcript:** `sources/transcripts/20241212_intel-arc-b580-battlemage-gpu-review-benchmarks-vs_JjdCkSsLYLk/` (auto-captions, `en-orig`)

## Context and caption notes

- Launch-day review, one day before retail launch. RTX 50 and the next RDNA cards were due in early 2025 and are not in the data.
- The auto-captions mangle model names: "RTX 4060" appears as "460" or "46300", "3060 Ti" as "360 TI", "3070" as "370", "4090" as "490", "B580" as "b58", "v580" or "p580". Context fixes these names.
- Several percentages are illegible: the captions print "177%", "225%" and "133%" where the surrounding text implies a much smaller gap. They are recorded as "illegible" below, not corrected.
- The video has **no GPU temperature, noise or clock data**. Power appears only in the idle and efficiency sections.

## Test setup

- New GPU bench: Ryzen 7 9800X3D overclocked to 5.4 GHz, under an Arctic Liquid Freezer III 420 mm. First time GN uses AMD as its permanent GPU bench CPU.
- About 25 GPUs tested. RTX 4080 / 4080 Super, 4070 Ti / Ti Super, 7900 XT and 7900 GRE were cut for time. RTX 4090 and 7900 XTX added as a ceiling. GTX 1060, GTX 1070 and a card captioned "gtx650" (illegible) added for upgraders.
- Cards with several VRAM configurations run in the default or first-launched configuration (e.g. RTX 4060 Ti 8 GB).
- Rasterized tests run native. RT tests use FSR Quality on every card; GN found FSR, DLSS and XeSS performance roughly identical where they coexist.
- Power: PMD2 (calibrated by Elmore Labs, validated against current clamps) on a PCIe slot interposer plus the PCIe power cables, so GPU power only. Labelled "experimental".
- Black Myth: Wukong RT chart labelled "experimental".

## Specs and prices (US$, December 2024)

| Item | Value |
|---|---|
| Arc B580 MSRP | 250 (pre-order on Newegg at this price) |
| Arc B580 config | 20 Xe2 cores, Battlemage; smaller than A750/A770 |
| Arc B580 default TDP | 190 W, single 8-pin on the tested card |
| Arc B580 PCIe link | PCIe 4.0 x8 (possible downside on old platforms; not tested here) |
| Arc B570 | Launches the month after (January 2025) |
| Arc A770 16 GB | 230-280 |
| Arc A750 | 200-240 |
| Arc A580 | about 170 |
| RTX 4060 | typically 300 |
| RX 7600 | price parity with B580 (about 250) |
| RTX 4060 Ti 8 GB / RX 7700 XT | 400-420 (about 60% more than the B580) |
| RX 7800 XT | 450-480 |

## Rasterized benchmarks

| Game | Res | B580 avg FPS | Comparisons stated |
|---|---|---|---|
| Final Fantasy XIV Dawntrail | 4K | 47, lows very close to avg | B580 +28.6% over RTX 4060; +15% over 4060 Ti; +16.5% over A770; +28% over A750. RX 7600 about 32. Upgrade from GTX 1060 6 GB +193%, from GTX 1070 +110%, a third card captioned "350" similar (illegible). 3060 Ti beats 4060 and 4060 Ti. RX 7800 XT +22% over B580; RTX 4070 +27%. |
| Final Fantasy XIV Dawntrail | 1440p | 86, good lows | B580 +3.4% over 4060 Ti; +9% over A770; +19% over A750 and RTX 4060; +31% over RX 7600. 7800 XT +40%; RTX 4070 +36%. RX 7700 XT (US$400) 98. |
| Final Fantasy XIV Dawntrail | 1080p | 124 | About 10 FPS (about 10%) ahead of A770 and RTX 4060. Lead over 4060: 28.6% (4K), 19% (1440p), 10% (1080p). 6700 XT now ahead. 4060 Ti 133, +7.6% over B580. |
| Starfield | 1440p | not stated | B580 behind RX 7600, RTX 4060 and 4060 Ti; ahead of A770, A750, A580. 4060 lead illegible ("177%"). 4060 Ti +42%. RX 7600 +5%. Weak 1% and 0.1% lows (frame pacing). |
| Starfield | 1080p | 51 | RTX 4060 about 10 FPS ahead, +21%, bigger lead in lows. RX 7600 +4%. 4060 Ti +44%. B580 +16% over A770, +27% over A750. |
| Resident Evil 4 | 4K | not stated | Roughly matches 4060 Ti (small 0.1% low deficit). +31% over RTX 4060, ahead in lows. +24% over RX 7600. |
| Resident Evil 4 | 1440p | 85, okay lows | 4060 Ti +7%. Lead over 4060 illegible ("225%", down from 31%). Lead over 7600 18% (from 24% at 4K). |
| Resident Evil 4 | 1080p | 128 (1% low 74, 0.1% low 63) | 4060 Ti +10%. B580 +19% over 4060. GN expected lows near 100-110 based on neighbours. |
| Baldur's Gate 3 (DX11) | 4K Ultra | 45 | Avg about equal to RTX 4060 and RX 7600, but lower lows. +6% over A750, +21% over A580; behind A770. |
| Baldur's Gate 3 (DX11) | 1440p | 74, acceptable lows | RX 6600 XT +14%; RTX 4060 +8%; RX 7600 matches the 6600 XT. 4060 Ti 100, +35%. B580 +7% over A750. A580 62. Frame pacing worse than 3060, 4060, 6600 XT. |
| Cyberpunk 2077 Phantom Liberty (Ultra, no RT, in-game city run) | 1440p | 53 | Roughly matches RTX 3070 (lower 0.1% lows). +36% over RTX 4060; similar lead over RX 7600; +12% over 4060 Ti 8 GB. |
| Cyberpunk 2077 Phantom Liberty | 1080p | not stated | Below 4060 Ti. +18% avg over 4060, but 4060 better frame-time consistency. 7600 similar to 4060. |
| Black Myth: Wukong (built-in bench, High) | 1080p | 46 | RTX 4060 54, +19%, better frame times. 4060 Ti 65, +42%. Near RX 7600 and RTX 3060. B580 +29% over A750, +38% over A580. |
| Black Myth: Wukong | 1440p | 35 | RTX 4060 lead 6.6%. RX 7600 below B580 in avg, same lows. A770 30. |
| Dragon's Dogma 2 (outside city) | 1440p | 44, good lows | B580, RX 7600 and RTX 4060 functionally equal. 3060 Ti leads the group. |
| Dragon's Dogma 2 | 1080p | not stated | RTX 4060 lead illegible ("133%"). RX 7600 +11%. |
| Dying Light 2 | 1440p | 63 | Ahead of 4060 Ti, 4060 and 7600 in avg and lows. Between 3070 and 6700 XT. RX 7700 XT +12% while 60% more expensive. |
| Dying Light 2 | 1080p | 87, good lows | Beats A770 and RTX 4060; behind 4060 Ti. |

## Ray-tracing benchmarks (FSR Quality unless stated)

| Game | Res | B580 avg FPS | Comparisons stated |
|---|---|---|---|
| Resident Evil 4, max RT | 4K | 50 | Competes with 4060 Ti in avg and lows; near 3070. RTX 4060 41: B580 +21%. RX 7600 not yet run. |
| Resident Evil 4, max RT | 1440p | 75, good lows | 3060 Ti ahead. +6% over RTX 4060. A770 71. RX 7600 65: B580 nearly +16%. 4060 Ti 91, +21%. 7700 XT 106. |
| Resident Evil 4, max RT | 1080p | not stated | Below RTX 4060, functionally tied. RX 7600 85: B580 +9%. 4060 Ti +29%. A card captioned "7500 XT" +40% (illegible, likely the 7700 XT; not confirmed). |
| Dying Light 2 RT | 1080p | 65, consistent | Slightly above A770; similar to 3060 Ti. 4060 Ti 73, +12%. Lead over 4060 illegible ("133%"). Nearly +30% over 6700 XT. RX 7600 45: B580 +44%. |
| Dragon's Dogma 2, max RT, no upscaling | 1080p | 44, lows a bit low | A770 ties avg, better lows. RX 7600 53, +20%. RTX 4060 54. |
| Dragon's Dogma 2, max RT, no upscaling | 1440p | 36, dips | RX 7600 about +10%. RTX 4060 similar to 7600, better lows. |
| Cyberpunk 2077 RT Medium, no upscaling | not stated | not stated | Competitive with 3060 Ti avg (lower 0.1% lows). RTX 4060 and 4060 Ti erratic frame pacing (memory bandwidth and VRAM). B580 +62% over RX 7600, better lows. |
| Cyberpunk 2077 RT Ultra | not stated | crash | System hard-locked on B580 only; none of 18+ other cards. Intel confirmed. |
| Black Myth: Wukong, High raster, Medium RT (experimental) | captioned "10 0p", likely 1080p | 34 | Ranks with RX 7800 XT. Intel's last-minute RT driver changed nothing. RTX 4060 beats 7900 XTX here. |

## Frame-time plots

| Test | Finding |
|---|---|
| Baldur's Gate 3, 4K | B580 often lower frame time than 4060, but frequent spikes up to about 20 ms |
| Dying Light 2, raster | B580 flatter and lower than 4060 across the pass |
| Cyberpunk 2077 RT Medium | RTX 4060 spikes above 120 ms, repeatable; B580 does not |
| Starfield, 1080p (B580 only, two passes) | Erratic, 13 to 53 ms range, micro-stutter |
| Final Fantasy XIV | B580 flat, one non-repeating spike; better than 4060 |

## Power and efficiency (GPU only, slot plus cables)

| Test | Arc B580 | RTX 4060 | RTX 4060 Ti | Others |
|---|---|---|---|---|
| Idle, Windows desktop | about 35 W | 11 W | not stated | A770/A750/A580 46, 45, 43 W; RX 6600 5 W; RX 6600 XT 6.2 W |
| Baldur's Gate 3, 1440p | 141 W; FPS/W not stated (4060 Ti +37%; B580 +68% over A580) | 126 W, slightly higher FPS | 0.71 FPS/W (best), 141 W | A580 0.31 FPS/W; A750 near A580. RX 7600 not tested |
| Final Fantasy XIV, 1440p | 0.51 FPS/W, 170 W (4th place) | 0.58 FPS/W, 124 W, about +14% | 129 W, +27% | B580 above 7800 XT, 6600 XT, 6600, 3060 Ti, Arc A-series |
| Final Fantasy XIV, 1080p | 161 W | more efficient | equal to 4090 (CPU-bound) | B580 above 7800 XT |
| Black Myth: Wukong, 1080p, no RT | 0.3 FPS/W, 146 W | 0.4 FPS/W, 121 W | not stated | B580 about equal to 7800 XT |
| Cyberpunk Phantom Liberty RT, 1080p | 4th place | +15% over B580 | not stated | B580 +29% over 7800 XT |

## Driver issues

| Issue | Count / detail |
|---|---|
| Game-breaking | 1: Cyberpunk RT Ultra hard lock |
| System hard crash/restart | 1, cause unknown |
| Alchemist launch bug reports, for comparison | over 40 |

## Creator's conclusions

- B580 is far better than Alchemist: drivers, software and frame times improved, but frame pacing still fails in some games (Starfield, Baldur's Gate 3 DX11).
- B580 scales well with resolution: leads grow at 1440p and 4K, and shrink or flip at 1080p against RTX 4060 and RX 7600.
- Trades blows with RTX 4060 and RX 7600 depending on game; "considerable value in some situations" at US$250 and below.
- RT is competitive, especially against AMD; Black Myth: Wukong RT is Nvidia territory.
- Idle power (about 35 W) is still higher than everyone else.
- GN is much more comfortable recommending Battlemage to mainstream buyers than Alchemist, with the caveat that it is only Intel's second generation; check other reviews.
- Value depends on the RTX 50 / RDNA pricing due in January 2025.

## Relevance to the build

- At 1440p the B580 (US$250) beats the RTX 4060 (US$300) in most games here: FF XIV +19%, RE4 ahead, Cyberpunk +36%, Dying Light 2 ahead. At 1080p the lead shrinks or flips (Starfield 4060 +21%, Wukong 4060 +19%).
- 12 GB vs 8 GB: the RTX 4060 stutters (120 ms spikes) in Cyberpunk RT Medium; the B580 does not.
- Frame pacing and driver risk remain; check the user's specific games before buying (inference).
- Gaming power 141-170 W vs 121-126 W for the 4060: about 20-50 W more heat in a 40°C room (inference from the table). Idle 35 W vs 11 W adds up on a PC left on.
- No temperature data: the 40°C margin cannot be judged from this video.
- Tested with a 9800X3D only; CPU overhead on slower CPUs and PCIe 4.0 x8 on PCIe 3.0 boards are not tested here.
- Prices are US$ MSRP at launch (December 2024); check Brazilian street prices.
