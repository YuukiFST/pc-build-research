# 157 · Gamers Nexus: RX 9070 XT review vs RTX 5070 Ti, RTX 5070 and RX 7900 XT (Sapphire Pulse)

- **Channel:** Gamers Nexus (Steve Burke)
- **Title:** AMD Radeon RX 9070 XT GPU Review & Benchmarks vs. 5070 Ti, 5070, 7900 XT (Sapphire Pulse)
- **URL:** https://www.youtube.com/watch?v=yP0axVHdP-U
- **Date:** 2025-03-05 (32 min)
- **Transcript:** `sources/transcripts/20250305_amd-radeon-rx-9070-xt-gpu-review-benchmarks-vs-507_yP0axVHdP-U/`
- **Captions:** auto-generated (`en-orig`).

## Test setup

- Launch review, filmed the day before the RX 9070 series went on sale; prices are MSRP, not street prices.
- Card: the title names the Sapphire Pulse RX 9070 XT. The transcript never says "Sapphire" or "Pulse", so it gives no detail on that card's cooler, clocks or fans.
- Comparison cards: RTX 5070 Ti (the captions call it the "$750 RTX 5070 Ti Prime", so an Asus Prime is inferred), RTX 5070, RTX 4080 / 4080 Super, RTX 5080, RTX 3090 / 3090 Ti, RX 7900 XTX, RX 7900 XT, RX 7900 GRE, RX 7800 XT, RX 6700 XT and older cards on the charts.
- Power is measured with a PMD2 interposer between the PCIe slot and the power cables, so it is GPU-only power.
- The video has **no temperature, noise, fan speed or clock data** in the transcript. Any such numbers, if shown on screen, are not in the captions.
- Caption notes:
  - Model names are mangled: "970 XT" / "97 XT" / "9xt" = RX 9070 XT, "570" / "507" = RTX 5070, "570 TI" / "55070 ti" = RTX 5070 Ti, "480" = RTX 4080, "490" = RTX 4090, "580" = RTX 5080, "390" = RTX 3090, "700 XT" = RX 7900 XT, "700 XTX" / "7800 XTX" = RX 7900 XTX, "700 GRE" = RX 7900 GRE.
    These readings come from context (the title, prices and GN's usual chart set); rows where the reading is uncertain are flagged.
  - Several percentages are illegible: "3 and 1.5%", "177%", "99.4%" (flagged per row, not corrected).
  - Only spoken numbers are recorded; chart values shown only on screen are not in the transcript.

## Specs and prices (US$, March 2025)

| Item | Value |
|---|---|
| Compute units | RX 9070: 56 CU; RX 9070 XT: 64 CU |
| AMD-rated TDP | RX 9070 220 W; RX 9070 XT 304 W (partners may go higher) |
| Memory (both cards) | 16 GB GDDR6, 20 Gbps, 256-bit |
| RT changes | Ray intersection rate doubled; two RT-accelerated blocks with shared 128 KB memory; BVH8 (captions: "bb8"); oriented bounding boxes; dedicated ray transform block |
| RX 9070 XT MSRP | US$600; GN calls it "the minimum" AMD had to hit and would have liked it "a little bit cheaper" |
| RTX 5070 Ti | US$750 MSRP ("Prime"); 9070 XT = 80% of its MSRP; GN jokes it is "available on sale for only $150 more" |
| RTX 5070 | US$549 MSRP |
| RTX 4080 Super | US$1,000 MSRP, replacing a US$1,200 MSRP card (the RTX 4080) |
| RTX 3090 Ti | No formal launch MSRP; typically close to US$2,000, occasionally US$1,500 |
| Newegg check, day before launch | Only one card in stock between US$450 and US$650, first party, not refurbished: the RX 7800 XT |
| Discrete GPU market share (as stated) | Nvidia about 90%, AMD the remaining 10%, Intel about zero |

## Summary numbers stated

| Comparison | Result |
|---|---|
| 9070 XT vs 5070 Ti, 4K raster (F1, Cyberpunk, RE4, Starfield, Warhammer 3, DD2) | Often within 6% either way (intro); "commonly within 5 to 6%" (recap) |
| 5070 Ti over 9070 XT, 4K raster breakouts | About 12% in Dying Light 2 and Black Myth: Wukong (non-RT) |
| 9070 XT vs RX 7900 XTX / 7900 XT | Approaches the XTX in some benchmarks; commonly around 7900 XT level, often between them |
| 9070 XT vs RTX 5070 | Beats it broadly |
| Ray tracing | Nvidia ahead "almost universally"; AMD gains big over its prior generation |
| Missing ROPs on some 5070 Ti cards | Would change performance by about 6-12% |

## Rasterized benchmarks (RX 9070 XT)

| Game | Res | 9070 XT avg | Comparisons stated |
|---|---|---|---|
| Dragon's Dogma 2 | 4K | 70 | Between RTX 4080 and 3090 Ti. 95% of the 5070 Ti at 80% of its MSRP. +14.8% over 7900 XT. +24% over RTX 5070 (70 vs 56). Frame pacing comparable. |
| Dragon's Dogma 2 | 1440p | not stated | 5070 Ti +3%; lows within variance. 7900 XTX +8%. +21% over RTX 5070. 7900 GRE gap to the 9070 XT larger. |
| Dragon's Dogma 2 | 1080p | 145 | 5070 Ti 151. 7900 XT 134: 9070 XT +8%. 7900 XTX (captions "7800 XTX") +8% over the 9070 XT. |
| Final Fantasy XIV Dawntrail | 4K | 68 | RTX 5070 78: +13.6% over the 9070 XT. 5070 Ti 97: +43%. GN flags these results as repeatable but lower than AMD's slides; possible outlier; der8auer saw similar in one game. |
| Final Fantasy XIV Dawntrail | 1440p | not stated | Only 2 FPS above 7900 GRE. 5070 Ti 187: +34%. RTX 5070 +10%. |
| Resident Evil 4 | 4K | 103 | Nearly tied with 4080 Super. Marginally above 7900 XT. +31% over RTX 5070. 5070 Ti lead illegible ("3 and 1.5%"). 7900 XTX +23%. |
| Resident Evil 4 | 1440p | not stated | About 5 FPS short of 5070 Ti. 4080 Super +5%. 7900 XTX 232: +20%. +27% over RTX 5070. |
| Resident Evil 4 | 1080p | not stated | Above 7900 XT, just below 5070 Ti. A card captioned "the 80" (probably RTX 5080) leads by 15%. |
| Black Myth: Wukong | 4K | not stated | 5070 Ti +12%. +14% over RTX 5070. About equal to 4070 Ti Super. 7900 XTX a few percent higher. |
| Black Myth: Wukong | 1440p | 83 | Good 1% and 0.1% lows pacing. 5070 Ti +5%. "580" (RTX 5080) lead illegible ("177%"). RTX 5070 72 (about 10 FPS lower); the 9070 XT also passes the 7800 XT. |
| Black Myth: Wukong | 1080p | not stated | Functionally equal to 7900 XTX in all three metrics. 5070 Ti ahead "on a technicality". |
| Starfield | 4K | not stated | About 2 FPS ahead of 5070 Ti. Roughly equals 4080 Super; not far from 5080. |
| Starfield | 1440p | not stated | Between 5070 Ti and 4080 Super, roughly tied with the 4080 Super. 7900 XTX +6%. |
| Starfield | 1080p | 127 (68 / 46) | Between 7900 XTX and 5070 Ti, little difference among the three; CPU headroom visible on the 5090/4090. |
| Dying Light 2 | 4K | 62 | Just ahead of 3090 Ti. +11% over RTX 5070. 5070 Ti +12%: 9070 XT gives 89% of the performance at 80% of the MSRP. |
| Dying Light 2 | 1440p | 118 | 5070 Ti 130, about +10%. 4080 Super a few frames above it. RTX 5070 106: 9070 XT +11%. 6700 XT 61 (near doubling). |
| Cyberpunk 2077 Phantom Liberty | 4K | 53 | 5070 Ti 50: 9070 XT +5.8%. +29% over RTX 5070. Technically above RTX 4080. 7900 XTX about 9% higher. |
| Cyberpunk 2077 Phantom Liberty | 1440p | 109 | No upscaling or frame generation. About tied with 5070 Ti; slightly above RTX 4080; clearly above RTX 5070. |

## Ray-tracing benchmarks (RX 9070 XT)

| Game | Res | 9070 XT avg | Comparisons stated |
|---|---|---|---|
| Black Myth: Wukong RT, upscaled | 4K | 29 | RTX 5070 40: +38%. 5070 Ti +78%. 7900 XTX 20: 9070 XT +45%. 7800 XT: 9070 XT +84%. |
| Black Myth: Wukong RT, upscaled | 1440p | not stated | About RTX 3090 level. RTX 5070 +37%. 5070 Ti +66%. +45% over 7900 XTX. |
| Black Myth: Wukong RT, upscaled | 1080p | 73 | Past 3090, approaching 3090 Ti. RTX 5070 +32%. 5070 Ti +53%. |
| Dragon's Dogma 2 RT | 4K | 61 | RTX 5070 49: 9070 XT +26%. 5070 Ti +2 FPS, +3.6%. 7900 XTX about 5 FPS ahead. |
| Dragon's Dogma 2 RT | 1440p | 103 | Ties 5070 Ti almost exactly. Previously the 7900 GRE sat below the RTX 5070 and the 7800 XT matched a 4070 Ti Super. |
| Dragon's Dogma 2 RT | 1080p | not stated | Around 5070 Ti and 4070 Ti Super. |
| Dying Light 2 RT, upscaled | 4K | 46 | Tied with 7900 XTX, just behind 3090 Ti. 5070 Ti +24%. RTX 5070 44: 9070 XT about +6%. |
| Dying Light 2 RT, upscaled | 1440p | 89 | Ties 4070 Ti Super and 3090 Ti; marginally above 7900 XTX. 5070 Ti +16%. 4080 Super and 4080 FE tied, near the 5070 Ti. |
| Dying Light 2 RT, upscaled | 1080p | 129 | 5070 Ti lead illegible ("99.4%"; the narration says the lead shrank sharply from 16%). |
| Resident Evil 4 RT, upscaled | 4K | not stated | Parity with 5070 Ti. +27% over RTX 5070. 7900 XTX +16%. |
| Resident Evil 4 RT, upscaled | 1440p | 180 | 5070 Ti marginal win. Above 7900 XT, below 7900 XTX. |
| Cyberpunk 2077 RT Ultra | 4K | 22 | 5070 Ti +23.5%. 9070 XT +26% over RTX 5070 in average FPS, but the 5070 stutters badly as its VRAM fills. |
| Cyberpunk 2077 RT Medium | 4K | 28 | Between 7900 XTX and RTX 4080. 5070 Ti +10% ("down from 24% at Ultra"). 4070 Ti and 5070 0.1% lows collapse (low VRAM). |
| Cyberpunk 2077 RT Ultra | 1080p | 71 (61 / 58) | RTX 5070 64; 9070 XT slightly ahead in 0.1% lows. 5070 Ti +20%. |
| Cyberpunk 2077 RT Medium | 1080p | 92 | 5070 Ti +12% (down from 20% at RT Ultra). |

## Power and efficiency (GPU-only power)

| Test | RX 9070 XT | RTX 5070 Ti | Others |
|---|---|---|---|
| Final Fantasy XIV, 4K | 310 W; efficiency near the bottom, between 7900 XTX and 3090 Ti | — | 7900 XTX 430 W. 7900 XT and RTX 5070 more efficient than the 9070 XT. |
| Final Fantasy XIV, 1440p | 0.45 FPS/W | 0.73 FPS/W, +62% | 9070 XT beats 6600 XT and 6700 XT; worse than 7900 XTX, 7900 XT and all modern Nvidia cards. |
| F1 24 RT, 4K | 0.18 FPS/W | 0.20 FPS/W, +11% | 9070 XT more efficient than RTX 5070 and much more than 7900 XT. |
| F1 24 RT, 1080p | 311 W, 0.51 FPS/W | 266 W, 0.62 FPS/W, +22% | 9070 XT ahead of RTX 4060 and Arc B580; +42% over 7900 XT. |
| Dragon's Dogma 2 RT, 1440p | 311 W, 0.33 FPS/W | Better | Better than 7900 XT. |
| Starfield, 1440p (raster) | 310 W, 0.34 FPS/W | 209 W, 0.48 FPS/W | Just above Arc B570 and 7800 XT; RTX 5070 also more efficient. Performance about equal to 5070 Ti, so the gap is power ("ISO work"). |

## Creator's conclusions

- The 9070 XT and 5070 Ti trade wins in raster, usually within about 5-6% at 4K; Nvidia keeps the lead in ray tracing, decisively in Black Myth: Wukong.
- AMD's RT improved massively over RDNA 3 (up to +45% over the 7900 XTX and +84% over the 7800 XT in Black Myth RT).
- The 16 GB of VRAM helps in heavy RT (Cyberpunk RT Ultra 4K), where the 12 GB RTX 5070 stutters.
- Nvidia stays ahead in efficiency, mostly through lower power draw at similar performance.
  GN agrees with AMD choosing performance over power and expects power to come down later.
- AMD wins cost per frame; US$600 was the minimum price AMD needed, and GN would have liked it a bit cheaper to grab mass-market attention while Nvidia stumbles.
- Real prices depend on launch-day stock and scalping; GN promised a follow-up on street prices.
- The RX 9070 pricing "doesn't make a whole lot of sense" and looks like an upsell to the XT (covered in video 41).

## Relevance to the build

- **Sapphire Pulse thermals and noise:** this video gives none (no °C, dBA, RPM or MHz in the transcript).
  Video 75 remains the only source: Pulse 62°C average GPU (hottest of the stock group) and 86°C VRM, "still safe, much hotter than other base models", and among the slowest 9070 XTs in gaming.
  Nothing here changes the pick of the XFX Swift (R$ 6,299.99) or Mercury (R$ 7,099.99) over the Pulse (R$ 6,899.99) for a hot room.
- **Board power:** the 9070 XT pulled 310-311 W in every test, above AMD's 304 W rating, matching the 310 W in video 41 (likely the same GN card and test runs, inference).
  The RTX 5070 Ti did similar work at 209-266 W, about 45-100 W less.
  This supports the 750-850 W PSU line for the 9070 XT build.
- **9070 XT vs 5070 Ti:** within about 5-6% at 4K raster for 80% of the MSRP (US$600 vs US$750), with 5070 Ti leads of 12% (Dying Light 2, Black Myth), 34-43% (Final Fantasy XIV, flagged as a possible outlier) and 16-78% in RT.
  This agrees with videos 42, 47, 48, 64 and 80: equal in raster, Nvidia ahead in heavy RT and efficiency; the Brazilian price gap decides it.
- **9070 XT vs RTX 5070:** +11-31% in raster except Final Fantasy XIV, and the 5070's 12 GB stutters in Cyberpunk RT Ultra 4K, matching videos 41 and 63.
- **40°C room:** about 310 W of GPU heat, against about 209-266 W for a 5070 Ti, raises case and room temperature more (inference).
  With GN testing near 21°C, roughly 19°C more ambient applies on top of video 75's numbers: the Pulse's 86°C VRM would be about 105°C (inference, as in video 75).
- Prices are launch MSRPs from March 2025, before street prices settled.
