# 34 · Ryzen 5 7600 review (with PBO)

- **Channel:** Gamers Nexus (Steve)
- **Title:** AMD's New $230 Ryzen 5 7600 CPU | Review & Benchmarks (ft. PBO)
- **URL:** https://www.youtube.com/watch?v=i2XeFkhR3nA
- **Date:** 2023-01-09 (CPU launch on 2023-01-10)
- **Duration:** 25 min
- **Transcript:** `sources/transcripts/20230109_amd-s-new-230-ryzen-5-7600-cpu-review-benchmarks-f_i2XeFkhR3nA/`
- **Sponsor:** HYTE Y60 case (captioned "height y60"; skipped).

## Question

Is the non-X Ryzen 5 7600 worth it against the 7600X, whose street price had already dropped, and against Intel's 12600K and 13600K?
Non-X parts are fully unlocked, so the video also tests how much Precision Boost Overdrive (PBO) recovers.

## Specs (as stated)

| Item | Ryzen 5 7600 |
|---|---|
| Cores / threads | 6 / 12 |
| TDP | 65 W (AMD's TDP formula; not a power figure) |
| PPT (actual package power limit) | 88 W |
| Max boost vs X parts | 100-200 MHz lower (across the three non-X CPUs) |
| Base clock vs 7600X | 900 MHz lower |
| Bundled cooler | Wraith Stealth (the smallest AMD stock cooler) |

The 7700 and 7900 get the Wraith Prism.
The captions describe the 7700 as "eight cores 12 threads" (general knowledge: an 8-core Zen 4 part has 16 threads, so this is a caption or speech error; left as captioned) and the 7900 as 12 cores / 24 threads.

## Test setup

- Gaming at 1080p with an RTX 3090 Ti.
  RTX 4090 tests were held back for the 7700/7900 reviews.
- Power measured at the 12 V EPS cables (CPU only, not full system).
- No memory kit, motherboard or CPU cooler for the tests is named in the audio.
- **No CPU temperatures are presented**, neither with the stock Wraith Stealth nor with an aftermarket cooler.

## Prices cited (US$, January 2023)

| Item | Price |
|---|---|
| Ryzen 5 7600 | US$230 |
| Ryzen 5 7600X, original list | US$300 |
| Ryzen 5 7600X, street at filming | about US$250 |
| Ryzen 5 7600X, street a few weeks earlier | US$240 |
| Core i5-12600K(F) | "about the same money" as the 7600 (KF); also "about 250" in the Blender section |
| Core i5-13600K | about US$320 ("90 dollars more" than the 7600) |
| Ryzen 7 5800X | around US$240 |
| Ryzen 7 7700X | US$350-400 |
| Ryzen 5 5600X launch price | US$300 |

AM5 motherboards are called "still far too expensive" at the time.

## Gaming benchmarks (1080p, RTX 3090 Ti)

"—" means the value is not spoken in the audio.

| Game | 7600 avg FPS | 7600 + PBO | 7600X | Other comparisons |
|---|---|---|---|---|
| Far Cry 6 | 155 | indistinguishable from stock | 3 FPS ahead, 1% lows no meaningful change | 5800X3D 181; 12600K tied; 13600K +19%; 7600 healthy lead over 5600X |
| CS:GO | 387 (captions place the 387 figure next to both the 7600 and 7600X; they are "within variance") | same | same | 7600 +27% vs 12600K, +6% vs 13600K, +13% vs 5800X3D; more than double a Ryzen 5 2600 |
| Final Fantasy XIV Endwalker | — | — | Ryzen 7000 tightly packed | 5800X3D tied; 5600X -19% vs 7600; 12600K tied; 13600K +17% |
| Rainbow Six Siege | just over 600 | identical | same | 13600K about the same; 7600 +11% vs 12600K; 5600X slower; two CPUs ahead are captioned "13700k and 3900k" (second name unclear in captions) |
| Total War: Warhammer 3 | — | — | — | GPU-bound, all CPUs the same; only a 2600 shows scaling |
| Shadow of the Tomb Raider | 253 | — | tied | 7600 +14% vs 12600K; 13600K shows no benefit |

Creator's gaming summary: X and non-X are functionally tied in every game, because games rarely hit the PPT limit.

## Power and efficiency (all-core, 12 V EPS)

| CPU | All-core power |
|---|---|
| Ryzen 5 7600 stock | 88 W |
| Ryzen 5 7600 + PBO | less than the 7600X (no number spoken) |
| Ryzen 5 7600X | 116 W (32% higher than the 7600) |
| Ryzen 5 5600X | 67 W |
| Core i5-12600K | 35% more than the 7600 (no watt figure spoken) |
| Core i5-13600K | 161 W ("nearly double") |

| Efficiency metric | Value |
|---|---|
| 7600 energy to finish the Blender render | 24.4 Wh |
| vs 7600X | 7600 is 20% more efficient |
| vs 5600X | 7600 "just above" the 5600X |

## Production benchmarks

| Test | 7600 result | 7600 + PBO vs stock | 7600X vs 7600 | Other comparisons |
|---|---|---|---|---|
| Blender (GN logo render, lower is better) | 16.7 min | +4% (recap) | 7600X 5% faster | 7600 26% faster than 5600X; just ahead of 5800X3D; 12600K 14% faster; 13600K 36% faster |
| Chromium compile (lower is better) | 86.8 min | +2% (recap) | about 5% faster | ties the 8-core 5800X; 7600 25% faster than 5600X (recap); 12600K 14% faster; 13600K 37% faster |
| 7-Zip compression (MIPS) | — | no change | 3% faster | tied with 5800X3D and 12600K; 13600K 40% faster |
| 7-Zip decompression (MIPS) | — | — | 7600 sits between 3700X and 7600X | 7600 +16% vs 5600X, +6% vs 12600K; 5800X 17% ahead of the 7600; 13600K 29% faster |
| Adobe Premiere (Puget score) | — | "tiny bump" | 7% higher | 12600K +9%; 13600K about +20% |
| Adobe Photoshop (Puget score) | — | "barely anything" | 2% higher | 7600 +7% vs 12600K |

## Value scenarios (creator's price chart)

| 7600X street price | Verdict |
|---|---|
| US$300 (launch price) | 7600 within about 5% of the X for US$70 less; "looks really good" |
| about US$240 | a 10-dollar gap; the non-X lacks purpose, just buy the X |
| rule of thumb | a price cut over US$20 makes the non-X the pick |

## Creator's conclusions

- The 7600 is a meaningful entry point to AM5 and gives up little versus the 7600X, especially in games.
- PBO helps little: 4% in Blender, 2% in Chromium, almost nothing in games, Premiere and Photoshop.
- The 13600K is faster in nearly all production work but costs about US$90 more and draws up to 161 W.
- Not recommended as a primary Premiere workstation; the Intel i5s serve that better.
- **Stock cooler:** the Wraith Stealth "is just not that good". It is fine for 65 W TDP / 88 W actual in a case with airflow (perforated front, top vents).
  For PBO, overclocking or a constrained case, buy an aftermarket cooler; the captions give it as "a 20 cooler" (the price is unclear in the captions).
- Most enthusiasts should save the money, buy the non-X, and tune it if they want the last few percent.

## Relevance to the build

- Supports the current Ryzen 5 7600 pick: gaming parity with the 7600X at 1080p, and 88 W all-core.
- PBO is not worth the extra heat for this user: 2-4% in all-core work, nothing in games.
  At 40°C ambient, extra heat for no gaming gain is a bad trade.
- The video has **no temperature data**, so it does not prove the Wraith Stealth is adequate.
  The creator's own caveat (fine only in a well-ventilated case) plus 18-19°C more ambient than a lab (inference) argues for a cheap aftermarket tower cooler.
- All prices are January 2023 US$ and are stale; the 7500F/7600 must be priced in Brazil today.
