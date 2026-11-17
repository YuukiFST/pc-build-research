# 39 · Core i7-14700K review

- **Channel:** Gamers Nexus (Steve)
- **Title:** Intel is Desperate: i7-14700K CPU Review, Benchmarks, Gaming, & Power
- **URL:** https://www.youtube.com/watch?v=8KKE-7BzB_M
- **Date:** 2023-10-17
- **Duration:** 27 min
- **Transcript:** `sources/transcripts/20231017_intel-is-desperate-i7-14700k-cpu-review-benchmarks_8KKE-7BzB_M/`
- **Sponsor:** GN store (tool kits, mod mats; skipped).

## Question

Is the 14th-gen "Raptor Lake Refresh" i7-14700K, the only 14th-gen part with a core-count change, a real upgrade over the 13700K, and how does it stand against AMD's X3D parts?

## Specs (as stated)

| Item | 13700K | 14700K |
|---|---|---|
| Cores | 8P + 8E | 8P + 12E |
| Threads | 24 | 28 |
| Max turbo | 5.4 GHz | 5.6 GHz (rumors of 6 GHz did not pan out) |
| E-core turbo | — | +100 MHz |
| Base clock | same | same |
| L2 cache | — | +4 MB (Intel's figure) |
| TDP | same | same |
| Socket | LGA1700 | LGA1700 (Z790; Z690 should work with a BIOS update) |

## Prices cited (US$, October 2023)

| Item | Price |
|---|---|
| Core i7-14700K MSRP | US$440 (as captioned) |
| Core i7-14700KF MSRP | the auto-captions cut the number ("45") |
| Core i9-14900K | US$600 (Newegg pre-order) |
| Core i9-13900K street | US$550-570 |
| Core i7-13700K street | around US$400 |
| Ryzen 7 5800X3D | US$320 (Newegg listings at US$360) |
| Ryzen 7 7800X3D | the captions say "under $4" (number cut); US$350 at a couple of US retailers recently |
| Ryzen 7 7700X | US$300-330 |
| Ryzen 9 7950X | US$590 |

## Test setup

- Brand-new test suite, not comparable to GN's earlier data.
- GPU: the captions name it only as "the 490" in the Rainbow Six 1440p section; the model number is not fully legible in the captions.
- Resolutions: 1080p and 1440p.
- Power measured at the EPS 12 V rails (CPU plus VRM losses, not system power).
- Unit-to-unit variance from GN's 68-CPU study: commonly 1-2%, which covers many of the 13th-to-14th-gen gaps here.
- **No CPU temperatures are presented** in this review; GN defers thermals to the 14900K review.

## Power (all-core Blender)

| CPU | Power |
|---|---|
| Core i9-13900K | 295 W |
| Core i7-14700K | 284 W |
| Core i7-13700K | around 280 W |
| Ryzen 9 7950X (captioned "750x") | 263 W (14700K draws about 20 W more) |
| Core i7-12700K | around 158 W (about the same as the 13600K) |
| Core i7-11700K | around 126 W (Intel guidance; some BIOS versions near 200 W) |
| Ryzen 7 5800X (as captioned) | around 108 W |
| Ryzen 7 7800X3D | 86 W |
| Core i7-8700K | about 84 W |
| Core i7-4770K | 83 W |
| Core i7-7700K | 78 W stock (overclocked figure unclear in the captions) |

The 14700K also out-draws the 12900K (no number spoken).
Power drops in gaming for every CPU, roughly uniformly.

| Energy to finish the Blender render (lower is better) | Wh |
|---|---|
| Core i7-13700K | 42.4 |
| Core i7-14700K | 37.7 |

The 5950X and 7950X are described as far more efficient (no Wh figure spoken).

## Gaming benchmarks

"—" means the value is not spoken in the audio.

| Game | Res | 14700K | Key comparisons |
|---|---|---|---|
| Rainbow Six Siege | 1080p | functionally tied with 5800X3D (~650 avg) | 7800X3D 717 avg; 14700K tied with 13900K, within 1% of 7700X, under 2% ahead of 13700K; R5 3600 owners would gain about 80%; 1% low standard deviation up to 10 FPS |
| Rainbow Six Siege | 1440p | in a cluster with 7700X, 5800X3D and a CPU captioned "13900 G" | AM5 leads; top end bound by the GPU; 7700X basically equals 14700K |
| F1 2023 | 1080p | the auto-captions cut the number ("47 FPS") | 7800X3D 511 avg (captioned "51 11"); 452 avg for a CPU captioned "5800 X"; 14700K +4.4% vs 13700K |
| F1 2023 | 1440p | functionally at the top, GPU-limited | +4.2% vs 13700K (sarcastic many-digit figure in captions starts "4.19"); the "5800 X" drops about 20 FPS vs 1080p |
| Baldur's Gate 3 (DX11) | 1080p | 106 avg | slightly behind 13900K; 1-2% ahead of 13700K; X3D CPUs well ahead; run-to-run SD 0.9 avg / 1.4 1% low / 4.1 0.1% low |
| Baldur's Gate 3 | 1440p | — | same scaling, still CPU-bound |
| Cyberpunk 2077 Phantom Liberty (no RT, SMT auto) | 1080p and 1440p | within error of 13700K | 7800X3D +24% avg; 5800X3D and 7700X also ahead of the 14700K |
| Final Fantasy XIV | 1080p and 1440p | near 256 avg | 13900K +2.3%; 14700K +3.18% vs 13700K; 5800X3D and 7800X3D bound at the same frame rate |
| Stellaris (simulation time, lower is better) | — | about the same as 13700K | everything walls at 30-31 s |
| Starfield (low) | 1080p | 126 avg | +7.6% vs 13700K; near 13900K; technically ahead of 7800X3D; Intel controls the top half |
| Starfield (high) | 1080p | — | similar lineup, truncated top end |

## Production benchmarks

| Test | 14700K | Comparisons |
|---|---|---|
| Blender (lower is better) | 8 min | 12% less time than 13700K; 13900K 9% better; 7950X 20% better; 7900X 7% behind the 14700K (captions: "gives up a 7% lead to the 14700 K") |
| 7-Zip compression | 171,000 MIPS | +9% vs 13700K; +4.6% vs a CPU captioned "7800x" (AMD's closest price competitor) |
| 7-Zip decompression | — | +12% vs 13700K; led by a prior-gen AMD CPU captioned "550x" by a margin captioned "177%" (both garbled in the captions) |
| Adobe Premiere (Puget) | 822 | +3.1% vs 13700K; 7950X leads by about 1% |
| Adobe Photoshop (Puget) | 1548 | tied with 13900K and 7900X; lead over 13700K captioned "3 and 1.5%" (unclear which figure applies) |

## Creator's conclusions

- The 14th gen is not a generational change; treat it as a slightly pre-overclocked 13th gen.
- Gaming gains over the 13700K are mostly 1-4% (one 7.6% case), within unit-to-unit variance.
- Production gains reach 9-12% in a few heavily threaded tests.
- Buy whichever of the 13700K and 14700K is cheaper; for gaming only, the extra money buys nothing.
- The X3D CPUs (7800X3D, even 5800X3D) are the stronger gaming options.
- Power is very high (284 W all-core); high-end cooling has become a necessity.

## Relevance to the build

- Does not change the AM5 pick: the 14700K draws 284 W all-core vs 86 W for the 7800X3D, with no thermal data, and LGA1700 is a finished socket (general knowledge).
  At 40°C ambient, that heat load needs a large cooler; the user's six-core AM5 pick avoids it.
- 2023 prices (US$440) are stale; video 22 lists US$370 in July 2026, and the DDR4 path there is also ruled out for new builds.
- General knowledge, not from this video: 13th/14th-gen i7/i9 later had an instability/degradation issue addressed by microcode updates; video 22 mentions this history.
