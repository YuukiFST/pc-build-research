# 164 · optimum: the lowest input lag PC specs

- **Channel:** optimum
- **Title:** The Lowest Input Lag PC Specs
- **URL:** https://www.youtube.com/watch?v=-QDoy7X0cOY
- **Date:** 2023-03-05 (12 min)
- **Transcript:** `sources/transcripts/20230305_the-lowest-input-lag-pc-specs_-QDoy7X0cOY/`
- **Captions:** `en`, fetched with `--lang en`; FPS and latency charts are on screen only

## Test setup

- PC latency by FrameView on GeForce; RTX 4090 vs RX 7900 XTX by the Reflex Analyzer of a 360 Hz Asus PG27AQN, 100 samples each. GPU test in Overwatch 2 at 1440p; CPU tests pair an RTX 4090 with Reflex.
- 7950X3D on DDR5-6000 CL36, 5800X3D on DDR4-3600 CL16.

## Numbers spoken

| Test | Result |
|---|---|
| Fast system, Valorant or Overwatch 2, end to end | 5-10 ms; slow systems 20-40 ms |
| RTX 4090 vs 3090, Overwatch 2 | 4 ms faster, about -30% |
| GTX 1080 Ti to RTX 4070 Ti | about double the FPS, half the lag |
| RTX 2080 Ti to 4090 (game unclear) | 18.3 to 9.5 ms |
| Reflex on a GTX 1060, Overwatch 2 | -25 ms, to 15 ms PC latency (2080 Ti level without Reflex) |
| Reflex on a 3090 | -3 ms; almost nothing on a 4090 |
| **CPU, Overwatch 2: 5800X3D vs 7950X3D** | **about 1 ms** |
| **CPU, Valorant: 5800X3D vs 7950X (captioned "7950")** | **0.5 ms** |
| CPU, F1 22: 5800X3D, 7700, 13900K, 7950X3D | basically no difference |
| CPU, Cyberpunk: 7950X3D vs 5800X3D | 1% lows over +40%, latency about 2 ms |
| RTX 4090 vs RX 7900 XTX | 0.5 ms (Overwatch 2), about 1 ms (Valorant) in favour of the 4090 |
| CPU tweaks and memory timings | "a percent or two"; Overwatch and Modern Warfare 2 results mixed |

## Creator's conclusions

- Priority: GPU, then CPU, then memory, then tuning. Any old GPU should use low-latency mode or Reflex / Anti-Lag.
- A 5800X3D or 13600K lands within 1-2 ms of the best CPU most of the time.

## Relevance to the build

- **The first Overwatch and Valorant CPU data here:** between modern CPUs the latency gap is 0.5-1 ms. A Ryzen 5 7600 was not tested.
- **Disagreement with a GPU-light esports build:** lower GPU load cuts latency (agrees with video 45). Dropping below the RX 9070 GRE would go the wrong way.
- Old data (2023) and an RTX 4090; the differences shrink on a slower GPU (inference).
