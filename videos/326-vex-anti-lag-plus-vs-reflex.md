# 326 · Vex (2023): AMD Anti-Lag+ vs Nvidia Reflex

- **Channel:** Vex
- **Title:** Anti-Lag+ vs Nvidia Reflex! | Why AMD Anti-lag+ is Great, but it Doesn't Matter.
- **URL:** https://www.youtube.com/watch?v=UCR-ntCwS-E
- **Date:** 2023-09-10
- **Duration:** 15 min
- **Transcript:** `sources/transcripts/20230910_anti-lag-vs-nvidia-reflex-why-amd-anti-lag-is-grea_UCR-ntCwS-E/`
- **Captions:** auto-generated (`en-orig`). "anti-like" and "anti-like plus" are Anti-Lag and Anti-Lag+; "AMT" is AMD; "Intel present one" is Intel PresentMon; "CAP frame X" is CapFrameX.
- **Sponsor:** none spoken.

## Test setup

| Item | Value |
|---|---|
| AMD GPU | RX 7800 XT (Anti-Lag+) |
| Nvidia GPU | RTX 3080 (Reflex, Reflex + Boost) |
| CPU | Ryzen 7 5800X3D (named in the Starfield comment) |
| Latency readings | "application latency" from Intel PresentMon via CapFrameX; Nvidia's performance overlay (render latency); AMD's new Adrenalin latency overlay |
| Averaging | five random points in each clip |
| Comparison | percentage reduction within each vendor; the vendors' latency numbers are not comparable to each other, since they may not measure the same thing |

- A capped frame rate gave the same latency with and without the feature (24, 25 and 24 ms in the capped example), so the tests run uncapped.
- No end-to-end (click-to-photon) instrument is used.

## AMD's claim (as shown)

| Item | Value |
|---|---|
| Anti-Lag+ latency claim | 45 ms down to 25 ms |
| Anti-Lag+ support | RX 7000 series and newer only |
| FSR 3 support | RX 5700 and newer (RX 6000 recommended), RTX 20 and newer (RTX 30 recommended) |
| Reflex support | GTX 900 series and newer |

## Results (latency reduction against the feature off)

| Game | Nvidia Reflex (RTX 3080) | Reflex + Boost | AMD Anti-Lag+ (RX 7800 XT) |
|---|---|---|---|
| Overwatch 2 | small (no figure) | -32% (Nvidia overlay); -7% FPS | -38%; smaller FPS hit than Reflex + Boost (no figure) |
| Fortnite | -11% | -13% | -30% (application latency; AMD overlay did not work in this game); FPS "really not bad" |
| Cyberpunk 2077 | about -50% | -51% (application latency about the same); no significant FPS cost | not supported in the game |
| The Last of Us Part I | — | — | -20% |

Application latency generally shows smaller reductions, since it is one part of the whole chain.

## Hands-on feel test

| Case | Off | On | Creator's feel |
|---|---|---|---|
| Anti-Lag+, RX 7800 XT, a game at "300 something" FPS (game not named in the audio) | about 7 ms | a little under 5 ms (about -2 ms) | "maybe" the tiniest difference |
| Reflex + Boost, RTX 3080 | about 8.8 ms | 8 ms flat; about +20 to 25 FPS | cannot notice a millisecond |
| Reflex, Cyberpunk 2077 | higher base latency | large proportional drop | "I could definitely feel that" |
| Anti-Lag+, The Last of Us Part I, 1440p native ultra | about 18 ms | no change | CPU-limited, so Anti-Lag+ did nothing |

- Starfield in New Atlantis goes CPU-limited even on the 5800X3D.
- He found the same with Reflex: under a CPU limit it only brings latency near what the CPU's maximum frame rate allows.

## Creator's conclusions

- Anti-Lag+ is impressive and has caught up with Reflex in many of these cases.
- Its problem is support: RX 7000 only, while Reflex runs on GTX 900 and newer and FSR 3 frame generation runs on older AMD and Nvidia cards, which must fall back to the weaker original Anti-Lag.
- Frame generation needs a latency reducer; when the game is CPU-limited the reducer does little, so frame generation may feel "mushy" on slower CPUs.
- It does not help AMD sell GPUs: an owner of an older Radeon gets more from Reflex on an Nvidia card.

## Relevance to the build

- **Feeds no pick.** Anti-Lag+ is superseded (general knowledge: AMD withdrew it in October 2023 after Counter-Strike 2 bans, and replaced it with Anti-Lag 2, which games integrate per title; not from this video).
  The builds' RX 9070 XT and GRE would use Anti-Lag 2 where a game ships it, so these numbers describe neither current option.
- Useful as method evidence: latency reducers cut the most in GPU-bound, low-FPS games (Cyberpunk -50%) and do little at high FPS or when the CPU is the limit, which matches video 240.
- The vendor overlays are not comparable to each other, so this video cannot say whether AMD or Nvidia has lower absolute latency.
- Related notes: video 240 (Reflex and Anti-Lag 2 shorten the render queue), video 299 (GN end-to-end latency), video 330 (Anti-Lag in FSR Redstone tests), video 164 (lowest input lag specs).
