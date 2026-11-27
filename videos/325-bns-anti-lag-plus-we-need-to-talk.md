# 325 · Battle(non)sense (2023): AMD Anti-Lag+ vs Nvidia Reflex vs an in-game frame cap

- **Channel:** Battle(non)sense (Chris)
- **Title:** AMD Anti-Lag+ | We Need To Talk
- **URL:** https://www.youtube.com/watch?v=K_k1mjDeVEo
- **Date:** 2023-11-22 (14 min)
- **Transcript:** `sources/transcripts/20231122_amd-anti-lag-we-need-to-talk_K_k1mjDeVEo/`
- **Captions:** `en` (clean, likely uploaded by the creator). The latency charts are on screen; most limiter and Anti-Lag+ results are spoken only as "significantly", "cut in half" or "by one third", and those stay as spoken.
  The tool is called "Display Latency Analyser Tool" in the captions; it reads as Nvidia's LDAT (inference).
- **Sponsor:** none spoken.
- **Age and versions:** November 2023, Windows 11 23H2. Anti-Lag+ was an RX 7000-only driver feature; after the Counter-Strike 2 bans AMD released a driver that disabled it entirely, still disabled when the video was made.
  That AMD later replaced Anti-Lag+ with Anti-Lag 2, integrated by developers through an SDK, is general knowledge, not stated in this video; video 240 mentions Anti-Lag 2 as a current feature.

## Test setup

- **Monitor:** Asus PG27AQN, 1440p 360 Hz.
- **GPUs:** RX 7600 and RTX 4060 Ti, each maxed out ("GPU-bound"). The rest of the PC is not named ("not the latest and greatest, still capable of maxing out the graphics cards").
- **OS:** two clean Windows 11 23H2 installs on two separate 1TB Samsung M.2 SSDs, one with AMD drivers, one with Nvidia drivers.
- **Instrument:** end-to-end latency analyser run from a separate PC, so its software sees neither the GPU nor the game. AMD's System Lag and other software overlays are not used ("do not tell the full story and in some cases are even misleading").
- **Conditions per game:** uncapped and maxed out; in-game frame cap; Anti-Lag+ (AMD) or Reflex On (Nvidia) with the cap off.

## Results: average system latency

| Game | GPU | Uncapped (maxed out) | In-game frame cap | Anti-Lag+ / Reflex, no cap |
|---|---|---|---|---|
| Fortnite | RX 7600 | **41.3 ms at 126 FPS** | 120 FPS cap: "significantly" lower | Anti-Lag+: about the same as the cap, -2 FPS |
| Fortnite | RTX 4060 Ti | **40.05 ms at 132 FPS** | 120 FPS cap: "significantly" lower | Reflex: "massive" reduction, -1 FPS |
| Overwatch 2 | RX 7600 | **50.75 ms at 131 FPS** | cap 6 FPS below the maximum: cut in half | Anti-Lag+: "significantly" lower, but beaten by the cap |
| Overwatch 2 | RTX 4060 Ti | not spoken | cut by 50% | Reflex: same as the cap, -1 FPS |
| Apex Legends | RX 7600 | **32.41 ms at 140 FPS** | 134 FPS cap (`fps_max` startup parameter): cut by one third | Anti-Lag+: does not reach the cap's result |
| Apex Legends | RTX 4060 Ti | not spoken | not spoken | Reflex: as good as the cap |
| Counter-Strike 2 | RX 7600 | not tested | not tested | Anti-Lag+ blocked by Valve: the game does not launch with that driver |
| Counter-Strike 2 | RTX 4060 Ti | not spoken | not spoken | Reflex lowers latency **more** than the in-game cap; same behaviour on other Nvidia GPUs and another PC |

## Anti-Lag+ against Reflex (as compared in the video)

| Aspect | Anti-Lag+ (AMD, 2023) | Reflex (Nvidia) |
|---|---|---|
| GPU requirement | RX 7000 (RDNA 3) only; AMD gave no reason | any Nvidia GPU released since 2014 |
| Integration | added by AMD, injecting code into the game engine and detouring DLL functions | SDK integrated by the game developer, with Nvidia support |
| Anti-cheat risk | triggered anti-cheat and got players banned in CS2; Valve blacklisted the driver; AMD disabled Anti-Lag+ in a new driver; only official statement found was the patch note, no apology; unknown whether bans were lifted | none, since the developer implements it |
| Game updates | can degrade or break support | maintained by the developer |
| First use | needs a full game restart after first activation in Adrenalin | in-game toggle |
| VRR | does not keep FPS inside the FreeSync range: a frame cap is still needed | with G-Sync, caps below the maximum refresh automatically |
| Consistency | varies between games | matched or beat the cap in every game tested |
| Coverage advantage | AMD can add any game without the developer | only the developer can add it |

Driver-level modes (the original AMD Anti-Lag and Nvidia Ultra Low Latency) are "frankly a waste of time": poking the engine from outside gives marginal savings with no noticeable effect, per "many videos over the years" (results not in this video). In 2021 Chris told an AMD engineer that Anti-Lag was beaten by an in-game frame cap and suggested a developer-integrated successor.

## Creator's conclusions

- A maxed-out GPU builds a render queue that adds latency; Anti-Lag+ and Reflex act as **dynamic frame caps** that keep the GPU just under full load, so they beat a static cap when FPS varies.
- An in-game cap alone cut latency by a third to a half in these games, but not every game has one, presets may cost FPS, and a static cap still spikes latency when the GPU maxes out.
- Reflex worked consistently; Anti-Lag+ matched the cap in Fortnite, fell short in Overwatch 2 and Apex, and could not run in CS2.
- AMD should lower the hardware requirement, ship an SDK and work with developers, "as they have done and are still doing for other AMD exclusive features".

## Relevance to the build

- **Bears directly on the Radeon picks** (RX 9070 XT / 9070 GRE in [gpu.md](../analysis/gpu.md)): it records that AMD's 2023 driver-injected Anti-Lag+ was withdrawn after anti-cheat bans, so a Radeon owner in competitive games should rely on an in-game frame cap below the GPU limit, or on Anti-Lag 2 where a game integrates it (Anti-Lag 2's status is general knowledge here and needs its own measured note).
- Supports [display-and-settings.md](../analysis/display-and-settings.md): an in-game cap a few FPS below the GPU limit cut latency by a third to a half on an RX 7600; with FreeSync a frame cap inside the VRR range is still required on AMD.
- Never enable a driver-injected latency feature in an online game with anti-cheat (video 325's CS2 case); Radeon Chill and the in-game limiter are the driver-safe and game-native options already listed in display-and-settings.md.
- Test is GPU-bound at 1440p on budget GPUs (RX 7600, RTX 4060 Ti) at 126-140 FPS; at the user's low-settings, high-FPS competitive play the GPU is less often maxed out (inference, consistent with videos 320 and 321).
- Related notes: video 240 (Anti-Lag 2 named), videos 320 and 321 (Reflex in 2020), video 327 (Reflex with a G-Sync cap), video 256 (limiter latency on a Radeon).
