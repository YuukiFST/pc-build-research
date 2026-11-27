# 327 · Battle(non)sense (2020): how to use G-Sync and Reflex Low Latency together

- **Channel:** Battle(non)sense (Chris)
- **Title:** G-Sync & Reflex Low Latency - How To Use Both
- **URL:** https://www.youtube.com/watch?v=Gub1bI12ODY
- **Date:** 2020-09-26 (11 min)
- **Transcript:** `sources/transcripts/20200926_g-sync-reflex-low-latency-how-to-use-both_Gub1bI12ODY/`
- **Captions:** `en`, fetched with `--lang en`. "velorent" / "valorem" is Valorant; "kept the frame rate" is "caps the frame rate". The closing lines repeat twice in the captions.
- **Sponsor:** not sponsored (stated); funded by Patreon.
- **Age:** September 2020, before the 2020-10 Reflex reviews (videos 320, 321); Overwatch had no Reflex at the time.
- **Type:** a settings guide built on Chris's earlier Reflex and G-Sync videos; no new measurements are shown, so there are no latency results.

## Three G-Sync configurations and where Reflex fits

| Configuration | Nvidia Control Panel | In game | Pros / cons spoken | Reflex Low Latency |
|---|---|---|---|---|
| **Essentials** | G-Sync on; Low Latency Mode Ultra; Preferred refresh rate "Highest available"; Max FPS at least 4 below the max refresh (140 for 144 Hz; lower on high-refresh screens, e.g. 232 for his 240 Hz) | highest refresh rate, exclusive fullscreen, V-Sync on; game or driver cap | fast to set up, no tearing; FPS and input delay inconsistent unless the PC holds the cap; latency rises sharply if GPU-bound | **Enable**: the setup is likely to get GPU-bound. It overrides Ultra Low Latency (leaving Ultra on does no harm) and, with V-Sync on, caps FPS below the refresh rate itself, so the cap becomes optional |
| **Smooth** | Low Latency Mode Off | cap at a value the PC can always maintain, at least 4 below the max refresh | stable frame times, consistent delay, never GPU-bound, G-Sync always active; finding the cap per game is time-consuming | No point: never GPU-bound, so it never engages (no harm either) |
| **Competitive** | Low Latency Mode Off (Ultra raises latency when CPU-bound outside the G-Sync range); Max FPS off | V-Sync off, cap off or above what the PC reaches | fast to set up, low latency; tearing near the bottom edge, and across the screen above the VRR range; inconsistent delay, "less of an issue" above 160 FPS; latency jumps if GPU-bound | **Enable** (On, or On + Boost, which disables GPU power saving and may lower latency a bit more) |

## Numbers spoken

| Item | Value |
|---|---|
| Minimum gap between cap and max refresh | 4 FPS (e.g. 140 on a 144 Hz display) |
| Chris's cap on his 240 Hz display | 232 FPS (8 below) |
| His Overwatch cap (Smooth configuration) | 160 FPS |
| FPS above which inconsistent delay matters less (Competitive) | 160 FPS |

## Creator's conclusions

- Reflex Low Latency prevents the latency rise of a GPU-bound scene and does not hurt when CPU-bound: "like a very good in-game frame rate limiter", but variable instead of fixed.
- In-game frame caps have less delay than the Nvidia Control Panel cap, so prefer them where latency matters.
- Fast Sync adds delay and, in his tests, a periodic stutter.
- Configuration can be chosen per game with Nvidia Control Panel game profiles.

## Relevance to the build

- The builds use Radeon GPUs and the monitor is not picked yet, so the Nvidia steps do not apply directly; the logic carries over (inference): with FreeSync, cap a few FPS below the maximum refresh (at least 4, more on high-refresh screens), prefer the in-game cap, and use a game-integrated low-latency mode when the GPU can max out.
- Video 325 adds the AMD difference: Anti-Lag+ did not keep FPS inside the FreeSync range, so a cap was still needed on Radeon in 2023, unlike Reflex with G-Sync here.
- Agrees with [display-and-settings.md](../analysis/display-and-settings.md) on "no cap below the GPU limit" for competitive games and on preferring the in-game limiter (videos 245, 250, 246); the 4-FPS margin is a concrete figure for the monitor guidance.
- Related notes: videos 320 and 321 (Reflex measured), video 331 (Reflex Latency Analyzer), video 325 (Anti-Lag+).
