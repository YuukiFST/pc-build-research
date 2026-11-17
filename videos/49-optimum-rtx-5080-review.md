# 49 · optimum: RTX 5080 Founders Edition review

- **Channel:** optimum
- **Title:** NVIDIA, this is a joke right? – RTX 5080.
- **URL:** https://www.youtube.com/watch?v=d7k4XWg-TcA
- **Date:** 2025-01-29
- **Transcript:** `sources/transcripts/20250129_nvidia-this-is-a-joke-right-rtx-5080_d7k4XWg-TcA/` (the video declares no language; fetched with `--lang en`)

## Test setup and caveats

- Card: RTX 5080 Founders Edition (same cooler as the RTX 5090 FE, per optimum).
- 12 games; comparisons against the RTX 3080, RTX 4080, RTX 4080 Super and RTX 5090. Resolution is not stated in the transcript.
- Open bench; 25°C room during the thermal test.
- Most per-game numbers are on on-screen charts not carried by the transcript; only spoken numbers are recorded here.
- Captions drop digits from model names ("80", "480", "380", "28 80ti", "880", "580", "90"). Models are identified from the title and context (inference).
- Black Ops 6 underperforms for an unknown reason, also on the RTX 4080, even after a retest.
- **No latency (ms), Reflex or esports FPS data.** Frame generation latency is discussed qualitatively only.

## Specs as stated

| Spec | RTX 5080 vs RTX 4080 / 4080 Super |
|---|---|
| Shaders | Slightly more |
| Process | Slightly smaller |
| VRAM | 16 GB (same), GDDR7 with higher bandwidth |
| Listed TDP | 360 W (4080 Super: 320 W) |

## Prices (US$ MSRP, January 2025)

| Card | MSRP |
|---|---|
| RTX 5080 | 1,000 |
| RTX 4080 | 1,200 (US$200 more than the 5080) |
| RTX 4080 Super | 1,000 |
| RTX 5090 | US$1,000 more than the 5080 at MSRP (2,000, inference from the stated gap) |

optimum expects the real-world gap to the 5090 to be larger than MSRP suggests.

## Performance

| Comparison | Result |
|---|---|
| RTX 4080 vs RTX 3080, average (12 games) | +36% (range 10% to 96%) |
| RTX 5080 vs RTX 4080, average | +14% |
| vs RTX 4080, Stalker 2 | +6% |
| vs RTX 4080, Black Ops 6 | +5% |
| vs RTX 4080, Cyberpunk 2077 | +4% |
| vs RTX 4080, F1 24 | +23% (highest) |
| vs RTX 4080, God of War (new) | +21% |
| RTX 5080 vs RTX 4080 Super, average | +9%; identical in some games |
| RTX 5080 vs RTX 3080, average | about +70%; over 2x in some games, with less power |
| RTX 5090 vs RTX 5080, average | 5090 about +50% |
| RTX 5080 vs RTX 4090 | Cannot beat it (no number) |

## Power and thermals

| Measurement | Value |
|---|---|
| Listed TDP | 360 W |
| Average power draw | 273 W |
| RTX 4080 Super (comparison) | 320 W card |
| Peak GPU temperature, 30 min full load, open bench, 25°C room | 65°C |
| Aftermarket triple-slot cards (optimum's estimate) | low 60s °C, even in a closed case |

## Frame generation and latency (qualitative)

| Case | Base FPS | With multi frame gen |
|---|---|---|
| RTX 5090 (from his 5090 review) | 75-80 | 240-250 |
| RTX 5080, same settings | 50-55 | no number; experience "far worse" |
| Target example | about 80 input | 250-260, saturating a 4K 240 Hz monitor |

- A lower base frame rate means a longer time between frames, more artifacting and greater latency; a 30-50 FPS input is "pretty unbearable".
- Use it only with an input of at least 60 FPS, in single-player games.
- **Never recommended for competitive games:** generated frames are delayed, and artifacts or ghosting hurt. For competitive games, set everything to the lowest settings and lower the render resolution if more frames are needed.

## Creator's conclusions

- Possibly the smallest generational jump in a decade; the 5080 looks more like a 5070.
- At equal shelf price, take the 5080 over the 4080 Super; more likely, a cheaper 4080 Super or a slightly pricier used 4090 is the better buy.
- Pointless upgrade from a 4080; meaningful from a 3080 or older.

## Relevance to the build

- Above the user's budget and resolution needs; no bearing on the 1080p or 1440p picks.
- The frame generation advice (60+ FPS input, never in competitive games) supports judging GPUs on native frame rates, not frame-gen figures.
- 65°C at 25°C ambient on an open bench. Inference: a 40°C room adds about 15°C of ambient margin.
- No esports latency or Reflex data.
