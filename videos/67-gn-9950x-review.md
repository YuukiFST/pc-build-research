# 67 · Gamers Nexus: Ryzen 9 9950X review

- **Channel:** Gamers Nexus (Steve Burke)
- **Title:** AMD Ryzen 9 9950X CPU Review & Benchmarks vs. 7950X, 9700X, 14900K, & More
- **URL:** https://www.youtube.com/watch?v=iyA9DRTJtyE
- **Date:** 2024-08-14 (29 min, launch review)
- **Transcript:** `sources/transcripts/20240814_amd-ryzen-9-9950x-cpu-review-benchmarks-vs-7950x-9_iyA9DRTJtyE/`
- **Captions:** auto-generated (`en-orig`). CPU names come out garbled ("950x", "750x", "595x", "7800 x2d", "4900 K"); this note writes them as 9950X, 7950X, 5950X and 7800X3D where the context is clear, and flags the cases where it is not.

## Test setup

- Board: X670 (AM5). The creator says 800-series chipsets are expected "within the next couple months".
- Memory: the usual Corsair DDR5-6000 kit ("DDR 56000" in the captions) could not run the manual timings on the 9000 series, so the 9000-series runs use a Lexar kit that is "not a precise match" and has fewer timing controls.
  The creator links this to more run-to-run variance in F1 24 on the 9000 series.
- The narration does not name the test GPU or the gaming resolution.
- Focus: production and power first; gaming only to check that the chip works and does not regress.
- Prices are US$, US market, at filming (pre-launch, around 2024-08-14).

### Core parking setup (dual-CCD parts)

- Only the 7950X3D, 7900X3D, 9900X and 9950X need it; the 7950X and 7900X (non-3D) do not.
  Single-CCD parts such as the 7800X3D are not on the list.
- AMD told reviewers 5 days after they received the CPUs, so GN threw away 5 days of data and restarted.
- Getting core parking wrong either way costs "double digit percentage" performance; the creator says it can "kill like half of the performance".
- Steps given: install AMD's latest chipset driver, update Windows, enable Game Mode and Game Bar (update Game Bar in the Microsoft Store), set the Control Panel power plan to Balanced (the Settings app power mode can then be Best Performance), reboot, run the on-screen command and leave the PC alone for a few minutes, then verify with `powercfg` in an elevated prompt.
  The exact commands are shown on screen only; the transcript does not contain them.
- After moving to a CPU that does not need core parking, AMD advises reinstalling Windows (or uninstalling and reinstalling the chipset driver). GN recommends a clean install.

## Prices (US$, around 2024-08-14)

| CPU | Price | Note |
|---|---|---|
| Ryzen 9 9950X | $650 | |
| Ryzen 9 7950X | about $520 | Repeated in the conclusion: "$520 now" |
| Threadripper 7960X | $1,400 | "Cheap HEDT part" |
| Ryzen 9 9900X | $500 | Upcoming |
| Ryzen 9 7900X | $360 | "Possibly a better contender" |
| Core i9-14900K | $546 | Intel recommendations paused pending microcode evaluation |

| Value comparison (conclusion) | Value |
|---|---|
| 9950X price over 7950X | 25% higher |
| 9950X performance over 7950X | "similar performance or maybe 12% better results at the high end" |

## Clocks

| Test | 9950X | 7950X | 9700X |
|---|---|---|---|
| Blender all-core | about 5000 MHz, spiky, no major dips | about 5100 MHz | about 4500 MHz (± 20 MHz; captions "plus orus 20") |
| Cinebench single-thread max | 5710-5725 MHz | 5750 MHz | 5525 MHz |
| Final Fantasy XIV all-core average | 4975-5000 MHz (averages in the parked CCD) | — | 5500 MHz |
| Final Fantasy XIV max core | 5670-5700 MHz | — | about 150 MHz lower than the 9950X ("surr a 150 MHz advantage") |

- In Final Fantasy XIV, the average of the 8 active 9950X cores aligns with its max core clock.
- In F1 24 the 9950X single-CCD boost often runs alongside its max single-core clock; the 9700X average is "frequently significantly lower".

## Peak power (Blender all-core, EPS 12 V rails)

| CPU | W | Note |
|---|---|---|
| Ryzen 9 9950X | 223 | |
| Ryzen 9 7950X | 251 | Measured previously |
| Core i9-13900K | about 70 W above the 9950X | No absolute number spoken |
| Ryzen 7 9700X | 87.6 | 9950X pulls about 136 W more |
| Ryzen 9 3950X | 137 | |
| Ryzen 9 5950X | 120 | |

## Efficiency

| Test | 9950X | Others |
|---|---|---|
| Blender, Wh (lower is better) | 26% less than the 7950X; neighbours the Ryzen 7 7700; less efficient than the 5950X | 7950X 29.5 Wh; 7950X Eco Mode 105 W 19.1 Wh (chart leader, just ahead of the 9700X, behind the PPT-limited entries) |
| 7-Zip compression, MIPS/W | "1,3 mips per watt" (the captions cut the number) | About the same as the 9700X with PBO; behind the 7600 ("7600 a" in captions, X or non-X unclear). 7950X not yet logged |
| Final Fantasy XIV, W | about 85 | 9700X about 10 W lower. 9950X FPS/W beats the 14700K and 14900K, below everything else |
| Cyberpunk 2077 Phantom Liberty, W | about 119 | FPS similar to the 9700X; "efficiency is through the floor" |
| Stellaris, simulations/Wh | 1.4 | 9700X about 1.8; 7800X3D "roughly doubling" the 9950X; only the 14700K and 14900K are below the 9950X |

- GN recommends 105 W Eco Mode over 65 W for the 7950X.

## Production benchmarks

| Test | 9950X | Comparisons |
|---|---|---|
| Blender (tile render, time) | Chart leader; 12% less time than the 7950X; 43% less than the 5950X and 3950X | 5950X and 3950X both about 10.4 min. "4900 K from Intel required 7.9 minutes" (captions garble the name; probably the 14900K, not confirmed) |
| Photoshop (Puget), points | 11,694 | Below the 9700X "by technicality" (same); +7% over 7950X; +33% over 5950X; +60% over 3950X. 7950X and 7700X within error. Intel's first entry is below the 7600X |
| Premiere Pro (Puget, extended), points | almost 11,000 | 14900K (standard and faster memory) equivalent; +31% over 5950X (5950X is near the 7600X); +42% over 3950X. 5950X was +9% over 3950X; 7950X was +26% over 5950X. 14700K and 14600K in the top part of the chart |
| Chromium compile, min | 66 | 7950X 73 (almost 10% reduction); 5950X 101; 3950X 106. 7950X cut 27% from the 5950X; 5950X cut 5.3% from the 3950X; 14900K roughly ties the 7950X |
| 7-Zip compression, MIPS | 205,000 | +5.9% over 7950X; 7950X was +39% over 5950X; 5950X was +7.5% over 3950X; 14900K nearly tied the 7950X; +71% over 9700X |
| 7-Zip decompression, MIPS | Chart leader | Lead over 7950X "1." / "6%" (the transcript splits the number across a paragraph break; likely 1.6%, not confirmed); +22% over "4900 K" at 229,000 MIPS (name garbled, probably the 14900K); 5950X sits between 14900K and 13900K; about double the 9700X |
| SPECworkstation LAMMPS, score | 6.93 | 7950X 6.61 (+5% for 9950X); 9950X ahead of 14900K |
| SPECworkstation FSI, score | 9.47 | 7950X 8.79 (+7.7%); +20% over 14900K; +61% over 5950X |

## Gaming benchmarks

| Game | 9950X | Comparisons |
|---|---|---|
| Dragon's Dogma 2 | No FPS spoken | About equal to the 7950X, technically slightly ahead; average similar to the 13600K and 5600X; lows good. 7800X3D "remarkably good value". Intel i7 parts near the top. 3950X slightly ahead of 3700X; 5950X slightly ahead of 5900X and 5800X |
| Baldur's Gate 3, avg FPS | 111 | About tied with 13700K, slightly ahead of 5700X3D; +2.9% over 9700X (0.1% lows technically worse, 1% lows similar); +5.2% over 7950X; +55% over 3950X; +28% over 5950X; 7800X3D +19.4% over 9950X; 14900K 121 with faster memory, 116 without |
| Stellaris, simulation time (s, lower is better) | 28.4 | 9700X 1 s (about 3.5%) faster; tied with 7800X3D; 7950X 33.3; 14700K and 14900K about 30.5. 5950X no different from 5600X and 5900X; 3950X slightly worse than 3700X |
| Final Fantasy XIV Dawntrail, avg FPS | 336 | +2% over 9700X; 7800X3D "the clear gaming chart leader" (no number spoken) |
| F1 24, avg FPS | 393.7 | 9700X 380 (about 3.5% gap) |

- Cyberpunk 2077 Phantom Liberty appears only in the efficiency segment; no FPS spoken.

## Creator's conclusions

- Do not buy the 9950X for gaming only; for gaming buy a 7800X3D.
- For production without AVX-512 focus, the 7950X at $520 is "far better value".
- The 9950X is worth considering for a new workstation running fully threaded loads (Blender-like) or AVX-512 applications.
- Avoid the 7950X3D; favor the 7800X3D for gaming and the 7950X for production, since most workstation apps do not use the extra cache.
- The generational gain feels like "a mid generation refresh", not a new platform.
- In games the 9950X is less efficient than almost any modern AMD CPU, but it matches or slightly beats the 9700X in FPS, better than the creator expected.
- AMD's late communication of the core parking requirement made the launch "a complete mess".

## Relevance to the build

- Not a pick for the 1080p/1440p gaming builds: the creator himself sends gamers to the 7800X3D.
- X3D evidence: the 7800X3D beats the 9950X by 19.4% in Baldur's Gate 3, leads Final Fantasy XIV, and roughly doubles its Stellaris efficiency.
- Ryzen 5 data is thin: the only Ryzen 5 references are relative (Dragon's Dogma 2 average similar to the 5600X; Premiere Pro 5950X near the 7600X; 7-Zip efficiency 9950X behind a 7600).
  No 7500F, 7600 or 9600X FPS numbers appear.
- Core parking and its Windows setup affect only dual-CCD parts (7900X3D, 7950X3D, 9900X, 9950X).
  Inference: a single-CCD Ryzen 5 7500F/7600 or 7800X3D does not need it, but moving from a dual-CCD part into one of them would, per AMD, call for a Windows reinstall.
- Memory: GN's DDR5-6000 kit would not hold manual timings on the 9000 series at launch (BIOS of August 2024).
  Inference: a 9000-series upgrade on the same AM5 board may need a memory retest; later BIOS versions may have fixed it.
- Power: 85-119 W in games and 223 W in Blender; no temperatures are given in this video.
  Inference: at 40°C ambient a Ryzen 9 would need far more cooling than the 7500F/7600 builds plan for.
- Prices are August 2024 US$ and must be rechecked for Brazil.
