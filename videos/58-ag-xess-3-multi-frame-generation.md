# 58 · Ancient Gameplays: XeSS 3 multi frame generation on Arc B580

- **Channel:** Ancient Gameplays (Fabio Pisco)
- **Title:** XeSS 3 Multi Frame generation is HERE!! Latency, Quality & General Usability
- **URL:** https://www.youtube.com/watch?v=neJMdc32oY0
- **Date:** 2026-02-11
- **Duration:** 20 min
- **Transcript:** `sources/transcripts/20260211_xess-3-multi-frame-generation-is-here-latency-qual_neJMdc32oY0/` (fetched with `--lang en`, track `en`; the header does not say whether the track is manual or auto-generated, and the text reads like auto-captions: "XCSS", "XSS", "LSS" for XeSS/DLSS)
- **Sponsor:** GVGMall software keys (skipped, prices recorded below for completeness).

## Context and caption notes

- Hands-on impressions video, not a benchmark run: the creator plays three games and narrates FPS read from the RTSS overlay. He was recording at about 3:00 a.m. while caring for his daughter and says the video is shorter on data than usual.
- **No latency number in milliseconds is spoken.** All latency statements are subjective ("very low", "lower than FSR 2x"). The overlay may show values on screen; this note records only the narration.
- The captions mangle names: "XCSS" / "XSS" = XeSS, "LSS" = DLSS, "XM X" = XMX, "igxcss_fg" and "igxcll" are the driver file names as captioned (exact spelling not verified).
- Multi frame generation (MFG) at launch shipped only for Intel's integrated B390 graphics (new APUs). The creator enables it on discrete Arc (A770, A750, B580 named) with a driver file swap.

## Test setup

| Item | Value |
|---|---|
| GPU | Arc B580 (named in the Expedition 33 power-draw remark; no other GPU named as the test card) |
| CPU | Not stated |
| Resolution | 1440p ultrawide (stated for Expedition 33 and Mafia; Battlefield 6 resolution not stated) |
| Monitor | VA panel (creator notes VA black smearing) |
| Driver | Intel 8425 package with two frame generation files copied from driver 8362 (see below) |
| Overlay / capture | RTSS (RivaTuner Statistics Server); OBS Studio recording, which the creator says hides smoothness and causes frame-time spikes on Arc |
| Latency reduction | XeLL on (mentioned for Battlefield 6) |

### Driver tweak (as described)

1. Download Intel driver 8362 (captioned "8362") and extract the installer with 7-Zip.
2. In the 8362 folder, search for `igx` and copy the two frame generation files (captioned `igxcss_fg` and `igxcll`).
3. Paste them into the 8425 driver folder, replacing the originals.
4. Uninstall the current driver (DDU suggested) and install the modified 8425 package.
5. The Intel Graphics app then shows "XeSS frame generation override": application choice, 2x, 3x, 4x. Any game with XeSS FG then runs at the chosen multiplier.

Note (inference): this is an unofficial driver modification; Intel had not shipped MFG for discrete Arc at video date.

## Results (narrated, RTSS readings)

| Game | Settings | No FG FPS | 3x FG FPS | 4x FG FPS | Notes |
|---|---|---|---|---|---|
| Battlefield 6 | XeSS native AA, no upscaling, XeLL | about 60 (base "50 something" with FG running) | 140 (range 60 to 140; later "up to 130") | 160 ("from below 60 FPS to 160") | Ideal 3x would be 180; the creator attributes the missing 40 FPS to the FG algorithm's own cost |
| Clair Obscur: Expedition 33 | 1440p ultrawide, high, XeSS Quality (58% render scale, "basically Balanced"), XeSS upscaler updated | "30-something", later "40-something" | 104 (creator also says it "doesn't feel like 90") | Not narrated | Frame-time spikes while recording, absent off-recording per the creator |
| Mafia: The Old Country | 1440p ultrawide, high, XeSS Quality (58%) | 48 ("40-something" / "50-something"; base later cited as 45) | 115, then 105 / 103 | Not narrated | UE5 title; creator cites B580 CPU overhead and poor optimization |

| Other number | Value |
|---|---|
| B580 power draw, Expedition 33 | about 110 W, versus 120 to 140 W expected; creator reads this as the GPU being under-utilized |
| XeSS Quality render scale | 58% (normally 66%; creator says it behaves like Balanced) |
| Theoretical 3x output from 60 FPS | 180 |
| FPS the creator says go to FG overhead (BF6, 3x) | 40 |
| Base frame rate suggested for 4x | about 100, with a 360 or 480 Hz panel |
| Intel discrete GPU market share (creator's figure) | about 1% "or even lower" |
| Sponsor prices (GVGMall, code SKG, 30% off) | Windows 11 key US$22, Windows 10 key US$15 (February 2026) |

## Qualitative comparison (creator's ranking, no measured numbers)

| Aspect | Creator's verdict |
|---|---|
| XeSS FG 2x vs FSR FG 2x latency | XeSS lower "in most case scenarios" |
| XeSS MFG 3x vs FSR FG 2x latency | XeSS 3x lower in most of his tests |
| XeSS MFG 4x vs FSR FG 2x latency | "lower or maybe equal" (intro) |
| 3x vs 4x latency | "basically the same" |
| 3x artifacts | Few, hard to spot even on a VA panel |
| 4x artifacts | Noticeable, worst on crosshairs and fast aiming |
| Frame-time graph | 3x reads flat in RTSS; 4x reads spiky (later in Mafia "not spiking"); DLSS FG reads spiky at every multiplier since DLSS 4 |
| Upscaler artifacts | Most visible artifacts (weapon ghosting, halos) come from the XeSS upscaler and FG amplifies them |
| XeSS upscaler quality | Much worse than DLSS 4 / 4.5 and FSR 4, even with XMX |
| Overall MFG ranking | 1. DLSS MFG, 2. XeSS MFG, 3. AMD (no official MFG, mods needed) |
| 2x FG preference | XeSS FG over FSR Redstone FG in most titles, for lower input latency |

## Creator's conclusions

- XeSS multi frame generation is "really good": very low latency and good quality; 3x is the most useful mode.
- 4x only with a high base frame rate (about 100 FPS) and a 360/480 Hz panel.
- With a 40 to 50 FPS base, 3x FG turns a "stuttery mess" into a much better experience for story-driven games; "60 FPS are the new 30" except for platformers and fighting games.
- Intel's FG is ahead of AMD's; a better XeSS upscaler would lift FG quality too.
- He wants Intel to open XeSS MFG to all vendors; he expects AMD users would then pick it over FSR FG.

## Relevance to the build

- Arc B580 (1080p build): a driver-file swap unlocks 3x/4x frame generation in XeSS FG games. It is unofficial, so treat it as an optional extra, not a buying reason (inference).
- No latency in ms was measured, so this video cannot test the repo rule "FG only above about 60 FPS input" (video 49). The creator happily uses 3x from a 40 to 50 FPS base in single-player games. That conflicts with the repo rule and stays a subjective view.
- Competitive games: he recommends no FG for them. He expects the most 4x artifacts on crosshairs, which fits the existing rule against FG in competitive play (video 49).
- B580 weak spots repeat here: Expedition 33 at about 110 W (under-utilized) and Mafia (UE5, CPU overhead). This matters for a Ryzen 5 7500F/7600 pairing; see videos 55 and 56 for overhead data.
- Radeon builds (RX 9060 XT / 9070 GRE / 9070 / 9070 XT): the creator rates FSR FG below XeSS FG on latency and says AMD has no official MFG at video date (February 2026). XeSS FG is not exposed to non-Intel GPUs here; his "AMD users would switch" is a wish, not a test.
- No temperatures or power beyond the 110 W remark; the 40°C ambient question gets no new data.
