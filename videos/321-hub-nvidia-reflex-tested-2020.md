# 321 · Hardware Unboxed (2020): Nvidia Reflex tested across GPU-bound and esports settings

- **Channel:** Hardware Unboxed (Tim)
- **Title:** Nvidia Reflex Tested, Huge Latency Improvements... Is There a Catch?
- **URL:** https://www.youtube.com/watch?v=yIsD6X3f3mQ
- **Date:** 2020-10-22 (22 min)
- **Transcript:** `sources/transcripts/20201022_nvidia-reflex-tested-huge-latency-improvements-is_yIsD6X3f3mQ/`
- **Captions:** auto-generated (`en-orig`). "ldap" is LDAT; "lg 27 gm 950" is the LG 27GN950; "reflux" is Reflex. The latency charts are on screen; only the values Tim speaks are below, and several results are spoken only as a reduction.
  One sentence reads "nvidia's ultra low latency mode doesn't improve the experience as null doesn't work with directx 11 titles", while earlier he says NULL works only with older DirectX 11 titles and not DirectX 12; the Fortnite test ran in DirectX 12, so the spoken "11" is likely a slip (inference).
- **Sponsor:** none spoken (Patreon plug only).
- **Age:** October 2020, RTX 3000 launch period; Reflex in Fortnite, Valorant, Warzone, Apex Legends.

## Test setup

- **Instrument:** Nvidia LDAT, total system latency from mouse click to on-screen action.
- **CPU and platform:** Core i9-10900K, 16GB DDR4-3200, MSI Z490 Unify (captioned "unified").
- **GPUs:** RTX 3090 Founders Edition, GTX 1650 Super, RTX 2060.
- **Monitors:** LG 27GN950 (4K 144 Hz) for the RTX 3090 and GTX 1650 Super runs; Asus ROG Swift PG259QNR (1080p 360 Hz, with Reflex Latency Analyzer) for the esports runs.
- **Sync:** G-Sync on and V-Sync off in the GPU-bound runs ("optimal V-Sync-related latency"); adaptive sync in the 360 Hz runs.
- **Reflex modes:** Off, On, On + Boost; NULL also checked in Fortnite.

## Results: GPU-bound, maximum quality

| GPU, game, settings | Resolution | FPS spoken | Reflex Off | Reflex On / On + Boost | Change |
|---|---|---|---|---|---|
| RTX 3090, Fortnite (Creative, DX12, Epic, max ray tracing, DLSS Performance) | 4K | about 45 | about 104 ms | under 50 ms | about half; On and On + Boost about the same; NULL no improvement |
| RTX 3090, Fortnite, same | 1440p | about 85 | not spoken | not spoken | -12 ms, "something I could notice" |
| RTX 3090, Fortnite, same | 1080p | not spoken | not spoken | not spoken | about -10 ms |
| RTX 3090, Valorant, max quality | all | over 600 | about 16 ms | about 16 ms | next to none |
| RTX 3090, Warzone, highest settings with ray tracing | 4K (and all others tested) | not spoken | not spoken | not spoken | about -3 ms, consistent at every resolution |
| GTX 1650 Super, Fortnite, Epic, no ray tracing | 1440p and 1080p | below 100 | not spoken | not spoken | about half |
| GTX 1650 Super, Valorant, highest quality | 4K | about 80 | not spoken | not spoken | -19 ms |
| GTX 1650 Super, Valorant, highest quality | 1440p | not spoken | not spoken | not spoken | -9 ms |
| GTX 1650 Super, Valorant, highest quality | 1080p | not spoken | not spoken | not spoken | -6 ms |
| GTX 1650 Super, Warzone, high quality | 1440p and 1080p | below 60 at 1080p; "around 50" | not spoken | not spoken | about -10 to -12 ms, "pretty hard to notice" |

Note: the 4K Fortnite result used DLSS Performance (upscaled), so it is not a native-rendering number; the other Fortnite runs keep the same settings, so they are upscaled too (the video does not change DLSS between resolutions; inference from "same" settings).

## Results: esports settings, RTX 2060, PG259QNR 360 Hz

| Game, settings | FPS spoken | Latency, Reflex Off | Reflex On | Change |
|---|---|---|---|---|
| Fortnite, low settings, no ray tracing, DLSS Performance, Epic draw distance | about 400 | 14 ms | 14 ms | none, "fully CPU bound" |
| Valorant, low settings | 600-1,000 | about 13 ms | about 13 ms | none |
| Warzone, low settings | not spoken (GPU-bound here) | not spoken | not spoken | about -4 ms |
| Fortnite, Epic settings, 1080p, 360 Hz vs 60 Hz at the same FPS, V-Sync off | not spoken | not spoken | not spoken | -9 ms at both refresh rates |

- Boost mode "hasn't done much" in the CPU-bound runs.
- The Reflex gain does not depend on refresh rate with V-Sync off, but lower refresh rates add their own latency, "so it's always better to be gaming at the highest possible refresh rate".

## Reflex Latency Analyzer and overlays

| Item | Finding |
|---|---|
| In-game overlay (Fortnite, Valorant) | Shows game-to-render latency, not total system latency |
| GeForce Experience latency overlay without RLA hardware | GPU-side latency only (render latency), not even game-to-render |
| RLA (PG259QNR + Asus ROG Chakram Core mouse) vs LDAT | within 1 ms; reads the G-Sync module's frame buffer, not the pixels |
| RLA usability | needs the capture area over a muzzle flash; suited to benchmark conditions, not general play |
| Asus PG259QN (non-RLA version of the same monitor), price | US$700 (October 2020, US) |
| Other RLA monitors | coming from Acer and Alienware |

## Creator's conclusions

- Reflex works and has no downside; it helps most when GPU-bound below 60 FPS, and on low-end GPUs at high settings. Gains vary by game: large in Fortnite, small in Warzone.
- **Next to useless for serious competitive players** already at 1080p, low settings and high FPS: they are CPU-bound, and Reflex is ineffective there, even on an RTX 2060.
- Expects a weaker CPU, such as a Ryzen 5 1600, to show less gain (creator's expectation, not tested).
- Reflex is GeForce 900 series and newer only, not on AMD GPUs; driver-based modes like NULL do not work in DirectX 12 games.
- **Not a reason to buy an Nvidia GPU** in October 2020: too few games; treat it like DLSS 2.0, a bonus to turn on where supported. AMD will need an answer.
- RLA is a niche tool for enthusiasts on expensive 1080p 360 Hz monitors; he doubts Nvidia's long-term support for it.

## Relevance to the build

- The builds use Radeon GPUs, so this is a comparison point: it says a vendor-exclusive latency mode was not a reason to pick a GPU in 2020, which matches judging the RX 9070 XT / 9070 GRE on native performance ([gpu.md](../analysis/gpu.md)). Whether that still holds against Anti-Lag 2 in 2026 is not measured here.
- For the user's competitive play at 1080p and low settings, the video shows Reflex-type modes gain nothing when the system is CPU-bound at high FPS (Fortnite 14 ms, Valorant 13 ms, unchanged); this supports [display-and-settings.md](../analysis/display-and-settings.md)'s "frame rate first" line.
- Several GPU-bound Fortnite results used DLSS Performance, so they are upscaled numbers; the Valorant and Warzone results are native.
- Agrees with video 320 (Gamers Nexus, same month): Reflex halves latency in GPU-bound Fortnite (about 104 to under 50 ms here, 103.7 to 52.7 ms there) and does nothing in Valorant (about 16 ms in both).
- Related notes: video 320, video 331 (RLA first look), video 327 (Reflex with G-Sync), video 325 (Anti-Lag+ vs Reflex, 2023).
