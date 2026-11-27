# 318 · Gamers Nexus: Intel Core Ultra 5 245K review

- **Channel:** Gamers Nexus (Steve Burke)
- **Title:** Intel Core Ultra 5 245K CPU Review & Benchmarks vs. 5700X3D, 13700K, & More
- **URL:** https://www.youtube.com/watch?v=WxXZlONu4Ig
- **Date:** 2024-10-25
- **Duration:** 27 min
- **Transcript:** `sources/transcripts/20241025_intel-core-ultra-5-245k-cpu-review-benchmarks-vs-5_WxXZlONu4Ig/`
- **Captions:** auto-generated (`en-orig`, unedited); many numbers are garbled and flagged below.
- **Sponsor:** Thermaltake Tower 600 case (skipped).

## Question

Is the US$310 Core Ultra 5 245K (Arrow Lake, launch review) worth buying against the 5700X3D, 9600X/9700X and Intel's cheaper 13th/14th gen parts?
A condensed review; methodology and the launch bugs are in GN's 285K review (video 37 is GN's 265K review).

## Test setup

- Power measured on EPS 12V plus ATX 12V from the 24-pin (the Asus board routes some CPU power there).
- Gaming at 1080p (F1 24 and Final Fantasy XIV also at 1440p); test GPU not stated in the audio.
- APO (Intel Application Optimization) toggled in some games.
- The 285K is also shown with DDR5-8600 in some tests.

## Specs (as stated)

| Item | 245K | 285K |
|---|---|---|
| Cores | 6 P + 8 E | 8 P + 16 E |
| Threads | 14 (no Hyper-Threading) | 24 |
| Advertised boost | 5.2 GHz | — |

## Prices cited (October 2024, US, before the reviews went live)

| CPU | Price |
|---|---|
| Core Ultra 5 245K | US$310 |
| Core i7 14700K | as low as US$350 (captioned "133%" more than the 245K; 350 vs 310 is about +13%) |
| Core i5 14600K | US$225-250 (about the 9600X's price) |
| Core i5 13600K | US$225 (dwindling supply) |
| Core i7 13700K | US$250 (stated in the Premiere section) |
| Core i9 12900K | US$280-300 |
| Ryzen 7 5700X3D | US$210-230 |
| Ryzen 7 7700X | US$280 |
| Ryzen 7 7800X3D | about US$480 |
| Ryzen 7 9800X3D | due November 7, 2024 |

## Clocks (Cinebench)

| CPU | Max single-core | All-core P-core average |
|---|---|---|
| 285K | about 5700 MHz | 5400 MHz |
| 14900K | 6000 MHz | 5100-5200 MHz |
| 14600K | about 5300 MHz | flat 5300 MHz |
| 245K | 5200 MHz (Intel's advertised max) | 5000 MHz |

## Efficiency

| Test | CPU | Power | Efficiency | Margin |
|---|---|---|---|---|
| 7-Zip compression | 245K | 108.1 W | captioned "11:30.6" MIPS/W (likely 1130.6, the auto-captions garble it) | above 285K (285K past its efficiency optimum); above 14900K |
| 7-Zip compression | 14600K | — | captioned "768.jpg" (cut) | — |
| 7-Zip compression | 9600X | — | captioned "112.8" MIPS/W (scale unclear) | — |
| 7-Zip compression | 5700X3D | — | 1281 MIPS/W | — |
| 7-Zip compression | Ryzen 7 7700 | — | 1436.2 MIPS/W (captioned "14362") | — |
| 7-Zip decompression | 245K | — | 1090 MIPS/W | +32.6% vs 14600K |
| 7-Zip decompression | 14600K | — | 821.9 MIPS/W | — |
| 7-Zip decompression | 5800X3D | — | — | 28% more efficient than 245K at about the same throughput |
| Baldur's Gate 3 | 245K | 71.5 W | 1.3 FPS/W (tied with 7700 and 9700X) | +44% vs 14600K |
| Baldur's Gate 3 | 5800X3D | 65.7 W | 1.8 FPS/W | 38.5% more efficient than 245K |
| Baldur's Gate 3 | 5700X3D | 51.1 W | larger lead (value on screen) | — |
| Baldur's Gate 3 | 14600K | — | 0.9 FPS/W | — |
| Final Fantasy XIV Dawntrail | 245K | 51.8 W | 4.3 FPS/W | +19% vs 14600K |
| Final Fantasy XIV Dawntrail | 9600X | about 10-11 W more | ahead (higher FPS) | — |
| Final Fantasy XIV Dawntrail | 14600K | — | 3.6 FPS/W | — |
| Final Fantasy XIV Dawntrail | 5700X3D | — | 7.7 FPS/W | +80% vs 245K |
| Stellaris | 245K | 53.5 W | 1.9 simulations/Wh (about tied with 5800X3D) | +46% vs 14600K |
| Stellaris | 5700X3D | — | 2.4 simulations/Wh | +26% vs 245K |

## Gaming

| Game | Result (FPS average unless stated) |
|---|---|
| Dragon's Dogma 2 | 245K captioned "955" (about 95 FPS); 9700X 91; 5700X3D 103 (+8.4% vs 245K); 245K about equal to 14600K; 285K vs 245K captioned "99.8%" (cut); APO no effect |
| F1 24, 1080p | 245K 307; 9700X 378 (+23%); 5700X3D 355 (+16%); 14600K +4% (FPS captioned "39", cut); 285K 344 (+12%); 245K +13.7% vs 12600K |
| F1 24, APO | 14900K +1.2%; 245K +1.8 FPS (almost 0.6%) |
| F1 24, 1440p | chart truncated; 245K still behind 13600K and 14600K, 12600K close below |
| Final Fantasy XIV Dawntrail, 1080p | 245K 220; 9700X +41%; 7700X 265; 5700X3D 301 (+37%); 14600K 248 (+12%); 285K 270 (+22%); APO +0.77% (within margin) |
| Final Fantasy XIV Dawntrail, 1440p | 9700X lead "only" 22% |
| Baldur's Gate 3 (Act 3 city) | 245K 92-93; 9700X +7%; 5700X3D 111 (+20%); 245K +6.2% vs 14600K, alongside the 9600X; 285K 100 (+8%); 285K with DDR5-8600 ahead (memory-limited 13700K/13900K/14900K) |
| Stellaris (simulation time, lower is better) | 245K 34.9 s; 4.6% less than 14600K; 8.9% less than 5700X3D; 285K 32.5 s (about 7% less); APO no effect |
| Rainbow Six Siege | 245K about 476; 9700X 621 (+31%); 5700X3D 526 (+10%); 14600K 517 (+9%); 285K +22.6%; APO no change |
| Starfield (captioned "loading screen field") | 245K 121; 9700X 117 (about 3% behind); 5700X3D 118; 14600K 127 (+5%); 285K about +18% |

## Production

| Test | Result |
|---|---|
| Blender (one GN intro frame) | 245K 12.6 min, about 1 min (7.4%) less than 14600K; 14700K captioned "95 minutes" (likely 9.5 min), 24% less time |
| 7-Zip compression | 245K 122,000 MIPS; 13600K +4.1%; also behind 14600K; just ahead of 7700X and 9700X; 7800X3D not far back; 285K stock 170k MIPS (tied with 14700K), large uplift with DDR5-8600 |
| 7-Zip decompression | 245K just ahead of 5800X3D, behind 5800X and 7800X3D; 14600K 137,000 MIPS (+16%); 285K 193k MIPS (+64%) |
| Chromium compile | 245K 134 min (tied with 14600K); 9700X 149 min (245K 10% less time); 13700K 105 min (21% less) |
| Premiere (Puget) | 245K 9824 points (between 7900/7900X above and 13600K/14600K below); 13700K captioned "10,6 2016" (cut); 285K +15% |
| Photoshop (Puget) | AMD dominates; 245K and 285K behind 13700K, 14700K and almost every modern AMD part |

## Power cost note

At US$0.50/kWh, recovering the 285K-vs-14700K price difference through power savings takes about three years of 8 h/day CPU-heavy gaming.

## Creator's conclusions

- Not ready for launch (BIOS bugs and features not enabled); do not buy now, wait a week for the 9800X3D and for Intel's fixes.
- Power and efficiency improved, sometimes impressively, but with performance regressions vs the 14600K in some games and production tests.
- In gaming the X3D parts always beat the 245K (5700X3D, 5800X3D, 7800X3D); AMD is also more efficient in gaming.
- Verdict: no place for Arrow Lake in the market right now; competitors on all sides at similar prices.

## Relevance to the build

- Launch-era (October 2024) data: the 245K is a weak gaming part, below even the AM4 5700X3D, and the later 250K Plus replaced it (videos 36, 319).
- The 5700X3D beats the 245K by 8-37% in four of the games; consistent with the AM4 X3D being a strong value part (build D).
- The 245K has launch bugs on record (GN's "not ready for launch"); under the user's rule this is a reviewer's warning against the 245K (inference: whether this applies today is unverified).
- Gaming power is low (51-72 W) but no temperatures are given.
