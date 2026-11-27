# 324 · Hardware Unboxed (2021): DLSS vs FSR input latency

- **Channel:** Hardware Unboxed (Tim)
- **Title:** DLSS vs FSR Input Latency - Which Does it Faster?
- **URL:** https://www.youtube.com/watch?v=-ajK3netvv4
- **Date:** 2021-09-17
- **Duration:** 12 min
- **Transcript:** `sources/transcripts/20210917_dlss-vs-fsr-input-latency-which-does-it-faster_-ajK3netvv4/`
- **Captions:** auto-generated (`en-orig`). "auras fi 27q-x" is the Aorus FI27Q-X; "ldap" is LDAT; "dss" and "cp limited" are DLSS and CPU limited; "fsi" is FSR.
- **Sponsor:** none spoken.
- Part two of a series; part one (DLSS latency against native, a week earlier) is not in this knowledge base.
- The absolute latency and FPS values are in on-screen charts; the audio gives the differences only.

## Test setup

| Item | Value |
|---|---|
| CPU | Ryzen 7 5800X |
| GPU | RTX 3080 (the only GPU that runs both DLSS and FSR) |
| Memory | 16GB dual-channel DDR4-3200 CL16 |
| Monitor | Gigabyte Aorus FI27Q-X, 1440p 240 Hz, adaptive sync, processing delay under 0.5 ms |
| Resolutions | 1080p and 1440p |
| Latency tool | Nvidia LDAT (verified against HUB's other methods in their 2020 Reflex testing) |
| Samples | at least a 50-sample average per measurement |
| Versions | the DLSS and FSR shipped in each game; no DLL swaps |
| Render resolution note | DLSS Quality and FSR Quality both render at 960p at 1440p output |

## Results

| Game | Condition | Result |
|---|---|---|
| Marvel's Avengers, 1440p ultra | GPU-limited | frame-rate-equivalent modes (e.g. DLSS Performance vs FSR Balanced): no latency difference; FSR Ultra Quality +8% FPS over DLSS Quality for -7% latency |
| Marvel's Avengers, 1440p ultra | same render resolution (960p, both Quality) | FSR +15% FPS and 12% lower latency |
| Marvel's Avengers, 1080p | CPU-limited, FPS tops out at about 190 to 195 (captioned "190 495") | FSR about 2 ms lower than the performance-equivalent DLSS mode, about 4% |
| Necromunda: Hired Gun, 1440p | CPU-limited once either upscaler is on | DLSS 1.0 to 1.5 ms lower at performance-equivalent settings |
| Necromunda: Hired Gun, 1080p | CPU-limited | DLSS 2 to 3 ms lower at the same frame rate; FSR Performance to DLSS Performance is a 6% latency drop |
| The Medium, 1440p and 1080p, high settings, RT ultra | GPU-limited throughout | performance-equivalent modes (FSR Balanced vs DLSS Performance, FSR Quality vs DLSS Balanced) about equal; latency tracks frame rate; no figure spoken |
| Chernobylite, 1440p ultra | mostly GPU-limited | DLSS Quality vs FSR Ultra Quality negligible; DLSS Performance vs FSR Quality a small DLSS edge, under 5%; DLSS up to 1 ms faster; FSR Balanced and Performance reach much higher FPS |
| Chernobylite, 1080p | CPU-limited | FSR slightly higher FPS across modes, up to 1 ms lower latency |

- In Avengers at 1080p both upscalers lowered latency against native rendering in every mode tested.
- The creator's explanation for CPU-limited results going either way: DLSS always replaces the game's TAA, while FSR runs on top of it, so the cost of each game's TAA decides the sign (his hypothesis, not tested).

## Creator's conclusions

- Input latency is not a reason to pick DLSS or FSR: at similar frame rates the difference is too small to feel.
- Latency follows frame rate; FSR's lower overhead at the same render resolution gives more FPS and so lower latency, not a faster pipeline.
- Under a CPU limit either upscaler gains little or nothing and can go below native, which usually looks better, especially at 1080p and 1440p.
  That makes both "not that useful for competitive latency-sensitive gaming at a high frame rate".
- Compare them on image quality, performance, availability and GPU support instead; he calls FSR "pretty trash" in Chernobylite and competitive with DLSS in The Medium.

## Relevance to the build

- **Agrees with the native-rendering rule:** in the CPU-limited, high-FPS case that competitive games are, upscaling buys little latency and can lose to native (creator's conclusion).
- **Feeds no GPU pick:** all results are upscaled, on an RTX 3080 with FSR 1 and 2021 DLSS; the builds use RDNA 4 cards and FSR 4, which this test predates.
- The core finding, latency tracks frame rate, matches videos 240 and 299.
- Related notes: video 240 (FPS, frame time and latency), video 299 (GN end-to-end latency, 2020), video 330 (FSR Redstone frame generation latency).
