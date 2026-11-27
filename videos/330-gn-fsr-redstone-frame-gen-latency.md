# 330 · Gamers Nexus: AMD FSR Redstone, frame generation image quality and latency, ray regeneration

- **Channel:** Gamers Nexus (Steve)
- **Title:** AMD FSR Redstone: Image Quality Frame Gen Comparison, Latency Benchmarks, & Ray Regeneration
- **URL:** https://www.youtube.com/watch?v=ERswhgYRr0w
- **Date:** 2025-12-10
- **Duration:** 26 min
- **Transcript:** `sources/transcripts/20251210_amd-fsr-redstone-image-quality-frame-gen-compariso_ERswhgYRr0w/`
- **Captions:** auto-generated (`en-orig`). "RA regeneration" and "radio generation" are ray regeneration; "XL" is Intel XeLL; "Andy" is AMD; "deninoiser" is denoiser; "Quadro Turbo R VTEC" is the in-game car.
  The latency tester is captioned "Tech team GB latency tester"; the device name is unclear in the captions.
- **Sponsor:** Montech HS01 and HS02 cases (skipped).
- GN had only a few days with the release; the test GPU is not named in the audio (the features run only on RX 9000 series cards).

## What Redstone is

| Item | Detail |
|---|---|
| Naming | FSR 4 renamed to plain "FSR"; "Redstone" covers the package; upscaling itself is not new |
| FSR frame generation (ML) | new machine-learned model, replacing the analytical model of FSR 3.1; enabled by in-game implementation or by driver override in games with FSR 3.1.4 or newer |
| FSR ray regeneration | neural-network denoiser for ray-traced data (normals, depth, diffuse, specular, radiance and optional light visibility as inputs); only in Call of Duty: Black Ops 7 at launch, not in Cyberpunk 2077 |
| FSR radiance caching | ML model pre-trained on a scene's light; infers radiance from as few as two ray intersections; in no game yet, expected in early 2026 (AMD) |
| GPU support | ML features officially RX 9000 only; earlier RDNA gets analytical upscaling and frame generation |
| Release | December 10, 2025 driver; Redstone SDK on GPUOpen and a UE5 plugin the same day |
| Prior art | AMD radiance caching white paper 2022, Nvidia's 2021 (part of RTX Global Illumination) |

## Image quality, frame generation (60 FPS in-game cap, 120 FPS capture, no FSR upscaling)

| Game | Redstone FG vs FSR 3.1 FG | Against FG off |
|---|---|---|
| Cyberpunk 2077 (driving through Corpo Plaza) | Redstone removes a false light strip near the tire, the underside flicker in sunlight, and almost all of FSR 3.1's front and rear ghosting (visible at full speed on 3.1); both double horizontal lines and hit the pole with double images; distant buildings break up on every other frame on both | FG off has none of these; FG looks smoother than stock 60 FPS but loses clarity; both FG versions seem to alter the real frames too (or Cyberpunk changes something when FG is on) |
| Marvel Rivals (Rocket, bots) | close to a toss-up, called for Redstone: less jitter in legs, shadows and effects, and it holds the area between head and gun where 3.1 blurs; Redstone worse on the gun when raising it (doubling, distortion) and in the mouse-shake test (more distortion, 3.1 more blur) | FG off has zero jitter on the effects where both FG versions jitter |

Playback in the video at 50% and 25% speed to show the artifacts.

## Latency (end-to-end, total system)

**Marvel Rivals, uncapped** (frame generation forces XeLL on and an uncapped frame rate; with FG off XeLL stays off, so the baseline has no latency reducer).
The FPS cap runs were skipped, since a cap would need external software.

| Setting | Average (ms) | 5% high (ms) |
|---|---|---|
| FG off, Anti-Lag off | 15.7 | 18.2 |
| FG off, Anti-Lag on | 14.9 (-5.1%, "not that far outside" error) | 17.5 |
| Redstone FG | 20.1 (the creator: stock is 22% lower than this) | 23.4 |
| Redstone FG + Anti-Lag | 20.5 | 23.8 |
| FSR 3.1 FG | 20.3 and 20.2 (two figures spoken) | not spoken |

**Cyberpunk 2077, uncapped**

| Setting | Average (ms) | 5% high (ms) |
|---|---|---|
| FG off | 34 | not spoken |
| FG off, Anti-Lag on | within error of 34 | within error |
| Redstone FG and FSR 3.1 FG | 39 to 40 (+4 to 8 ms depending on average or highs), within error of each other | not spoken |
| FG + Anti-Lag | within error of FG without it | within error |

AMD told GN that Anti-Lag 2 is on by default in Cyberpunk in this test configuration, so the driver toggle changes nothing.

**Cyberpunk 2077, 60 FPS cap**

| Setting | Average (ms) | 5% high (ms) |
|---|---|---|
| FG off | 40.5 | 48.7 |
| Redstone FG | 45.7 | 60.4 |
| FSR 3.1 FG | about the same as Redstone | about the same as Redstone |

- Frame generation also widens the gap between average and 5% high, so latency becomes less consistent and the game less predictable.

## Ray regeneration (Black Ops 7 multiplayer benchmark, ultra, FSR off, RT high, then RT low)

- On: more light on the back of the hand, more edge lighting on the pistol, the pool looks less muddy and higher resolution; reflective floor tiles sharper with less grain; brighter puddles with more edge lighting; darker shading on the horizon.
- Underwater: few differences.
- RT low: same places differ, at lower RT quality overall.
- Missile impacts vary run to run, so they are not a fair A/B.

## Creator's conclusions

- Redstone frame generation looks better than FSR 3.1's in Cyberpunk and slightly better in Marvel Rivals, and still doubles images.
- Frame generation costs latency in both games (about +4 to 8 ms), and Redstone and FSR 3.1 cost the same.
- Anti-Lag did little in either test: within error in Rivals, already on by default in Cyberpunk.
- Ray regeneration helps reflections, but it ships only in a multiplayer mode where players turn RT off, which limits testing.
- AMD's naming is "a complete mess"; GN plans more testing as Redstone reaches more games.
- Lossless Scaling (US$7 on Steam) frame generation is covered in a separate GN video.

## Relevance to the build

- **Feeds no GPU pick** (native-rendering rule): every frame generation and ray regeneration result here is upscaled or generated, and labelled as such.
- **Confirms frame generation stays off in competitive games** on the builds' RX 9070 XT and GRE, which can run Redstone: +4.4 ms average in Marvel Rivals (15.7 to 20.1) and +5 to 6 ms in Cyberpunk, with worse 5% highs (48.7 to 60.4 ms at a 60 cap). This agrees with video 49.
- Anti-Lag 2 gave at most about 5% in Marvel Rivals, within GN's error, so it is not a reason to choose a Radeon or a GeForce.
- Related notes: video 49 (frame generation latency), video 240 (frame generation FPS does not improve responsiveness), video 299 (GN end-to-end latency method), video 324 (DLSS vs FSR latency), video 326 (Anti-Lag+ vs Reflex).
