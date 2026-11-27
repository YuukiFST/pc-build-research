# 320 · Gamers Nexus (2020): Nvidia Reflex, Ultra Low Latency and the Reflex Latency Analyzer, measured with LDAT

- **Channel:** Gamers Nexus
- **Title:** NVIDIA Reflex Benchmarks, Latency Reduction & Analyzer, 360Hz Display, & Mice
- **URL:** https://www.youtube.com/watch?v=pqP3zPm2SMc
- **Date:** 2020-10-13 (37 min)
- **Transcript:** `sources/transcripts/20201013_nvidia-reflex-benchmarks-latency-reduction-analyze_pqP3zPm2SMc/`
- **Captions:** auto-generated (`en-orig`). "ldap" is LDAT; "null" is Nvidia Ultra Low Latency (NULL); "251.4 milliseconds" reads as "to 51.4 milliseconds" (the 54.1 ms result drops to 51.4 ms); "cameron's nexus" / "camerasaccess" is Gamers Nexus. The latency charts are on screen; only the values Steve speaks are below.
- **Sponsor:** Corsair Dark Core RGB Pro wireless mouse (claims spoken: sub-1 ms wireless response, 18,000 DPI sensor, 2,000 Hz polling rate). Nvidia sent the 360 Hz monitor and two mice, and asked repeatedly that GeForce Experience be covered.
- **Age:** October 2020, RTX 3000 launch period; the Reflex overlay and GeForce Experience performance panel were in beta.

## What each "Reflex" piece is (as described in the video)

| Feature | Where it lives | Requirement spoken |
|---|---|---|
| Reflex Low Latency mode (Off / On / On + Boost) | In-game option, added by the developer per game through the Reflex SDK | GeForce 900 series or newer; not a driver-level feature |
| Nvidia Ultra Low Latency (NULL) | Nvidia Control Panel, "Low Latency Mode": Off lets the engine queue 1-3 frames; On limits the queue to 1 (old "max pre-rendered frames = 1"); Ultra submits the frame just in time | 900 series or newer, any game the driver mode affects |
| Boost | In-game, bundled with Reflex | Same as "Prefer maximum performance" power mode: keeps boost clocks under light (CPU-bound) load; costs power |
| Reflex Latency Analyzer (RLA) | Hardware in the G-Sync module of select new 360 Hz monitors; reads frame-buffer luminance in a user-set screen area | Cannot be added to existing G-Sync monitors; G-Sync Compatible / FreeSync monitors do not have it |
| Reflex performance overlay | GeForce Experience (needs login), not the plain driver | Not visible on the scriptwriter's GTX 1070 Ti system; no log file output |
| RLA-compatible mice | Plugged into a specific USB pass-through port on the monitor; report their own click latency | 4 compatible mice at the time, 3 with public firmware; Razer DeathAdder V2 Pro the only wireless one listed |

Games named with Reflex support or announced support: Call of Duty Modern Warfare and Warzone, Valorant, Fortnite (supported); Apex Legends, Destiny 2, Mordhau (announced).

## Test setup

- **Instrument:** Nvidia LDAT (external luminance sensor), with a Logitech G203 mouse, for every game test; RLA was used only in the validation test because it had no logging and showed only a rolling average of the last 20 clicks.
- **GPU:** RTX 3080 on an existing GN GPU bench (CPU not spoken).
- **Monitor:** Dell / Alienware AW2521H, 1080p 360 Hz with RLA. Adaptive sync (G-Sync) disabled for all tests. Hardware-accelerated GPU scheduling disabled.
- **Resolution:** native 1920x1080 unless stated; Warzone also run at 200% resolution scale.
- **Reflex setting tested:** On + Boost.
- Fortnite in Battle Lab (repeatable, offline); Warzone in the small training match with bots. Valorant's anti-cheat was stopped manually before the other games were tested.
- FPS figures are single rough passes, only to check that Reflex has no hidden FPS cost.

## RLA validation against LDAT

| Check | Result |
|---|---|
| Logitech G203 average click latency, from Nvidia's mouse database | 3.2 ms |
| RLA (PC + display) plus 3.2 ms vs LDAT, G203 | RLA about 0.2 ms lower on average |
| SteelSeries Rival 3, modified (resistor and wires soldered) to work with both RLA and LDAT, flashing speed-of-light utility | RLA 373 µs lower than LDAT on average |
| Same comparison in games with latency over 100 ms | RLA still 300-400 µs lower |
| LDAT trigger threshold | about 6% change in brightness |
| RLA luminance sensitivity settings | 3 settings; changing them made no difference |
| RLA and LDAT reporting resolution | 100 µs (overlay shows ms to one decimal) |
| Mouse latency measured (Logitech G Pro, Rival 3) and inferred (G203) | all small and consistent, around 3 ms |

GN's reading: the small, consistent offset comes from RLA seeing the frame buffer instead of physical pixel brightening; "RLA is accurate within reason".

## Results: average total system latency (ms), RTX 3080, 1080p

| Game, settings | Baseline | NULL + max performance | Reflex On + Boost | FPS |
|---|---|---|---|---|
| CoD Warzone, max settings with RTX | 34.25 | not spoken | 34.29 (within error) | not spoken |
| CoD Warzone, max + 200% resolution scale | 54.1 | not spoken | 51.4 | "essentially free" (one pass, value not spoken) |
| Fortnite, max settings with RTX (ray tracing), no DLSS | 103.7 | 101 | **52.7** (49% lower) | "well below 60" |
| Fortnite, max settings, RTX off | 20.3 | not spoken | 20.5 (no gain) | 244.6 vs 240.7 average, "well within test variance" (which value is Reflex is not spoken) |
| Valorant, max (1080p) | at most 16 ms average in every run | slightly higher, by under 1 ms | no significant change | not spoken |
| Valorant, minimum settings (1080p) | 14.9 | not spoken | 15 | rough averages on screen only |

## Creator's conclusions

- **Reflex Low Latency mode is the useful part:** essentially free in FPS, it cut Fortnite's latency in half when the GPU was the bottleneck; "a 40 50 millisecond change" in one title. It does little or nothing when the GPU is not the bottleneck (Fortnite with RTX off, Valorant, Warzone at native).
- It is most useful at low frame rates: high settings, high resolution, or older GPUs. Use it without Boost unless needed, since Boost raises power draw.
- **Frame rate first:** competitive players gain more by lowering settings for higher FPS (Fortnite 103.7 ms with RTX vs 20.3 ms without) than from Reflex.
- NULL plus max performance gave a marginal 103.7 to 101 ms in Fortnite, "barely anything" next to Reflex.
- **RLA:** accurate, useful "exactly once per game" for most people; aimed at latency-obsessed competitive players with a 1080p 360 Hz monitor. GN keeps using LDAT.
- **Performance overlay and RLA mice:** "the bottom of the reflex totem pole"; mouse latency is near-constant (about 3 ms) and the only action it suggests is buying another mouse.
- Criticises GeForce Experience's mandatory login. Plans to test AMD's own latency features (Anti-Lag) once RDNA 2 cards arrive.

## Relevance to the build

- The builds use Radeon GPUs, so Reflex itself is not available; the video matters as the reference for what a game-integrated latency mode can do and for its limits: the large gain appears only when the GPU is the bottleneck (here below 60 FPS with ray tracing), and it vanishes at competitive settings.
- Supports the existing rule in [display-and-settings.md](../analysis/display-and-settings.md) that FPS first lowers latency: Fortnite went from 103.7 ms to 20.3 ms by turning off ray tracing on the same GPU.
- The driver-level queue limit (NULL) gave about 3% (103.7 to 101 ms) where Reflex gave 49%; whether AMD's driver-level Anti-Lag behaves the same way is not measured here (see video 325 for Battle(non)sense's view on driver-level modes, and video 240 for Anti-Lag 2).
- Ages: 2020 drivers, RTX 3080; native 1080p only, no upscaling used for the Reflex results.
- Related notes: video 299 (GN's earlier latency methodology, 2020), video 321 (Hardware Unboxed's Reflex test, same month), video 331 (Battle(non)sense's first look at RLA), video 164 (optimum, Reflex on older GPUs).
