# 285 · Hardware Unboxed: 16GB vs 32GB vs 64GB, RAM usage in 30+ games

- **Channel:** Hardware Unboxed (Steve)
- **Title:** How Much RAM Do Gamers Need? 16GB vs. 32GB vs. 64GB
- **URL:** https://www.youtube.com/watch?v=mklCPWNyJC0
- **Date:** 2024-06-18 (14 min)
- **Transcript:** `sources/transcripts/20240618_how-much-ram-do-gamers-need-16gb-vs-32gb-vs-64gb_mklCPWNyJC0/`
- **Captions:** auto-generated (`en-orig`, unedited). "RTX 490" is the RTX 4090; "Core I 999" is the Core i9-9900K.
  HUB's previous benchmark video on this topic was in 2018.

## Test setup

- CPU: Ryzen 7 7800X3D. GPU: GeForce RTX 4090 (chosen so no assets spill from VRAM into system RAM).
- Memory: 64GB of DDR5-6000.
- Settings: highest quality preset at 1440p.
- Background: monitoring tools and game launchers such as Steam; idle use 4.5GB.
- Method: over 30 games, 20 minutes each, logging RAM use; then a RAM-disk test in Hogwarts Legacy, partitioning off memory to leave 64, 32, 16 and 8GB usable with everything else identical.
- The creator avoids comparing physical kits because 2x8GB DDR4 is single rank and 4x8GB is dual rank, which often gave a large gain even in games that did not need over 16GB.

## RAM usage (1440p, highest preset, RTX 4090)

| Game | RAM used |
|---|---|
| Hogwarts Legacy | 22GB (the most demanding) |
| Ratchet & Clank | 14.7GB |
| The Last of Us Part One | "very memory hungry" (figure on screen only) |
| Star Wars Jedi: Survivor | "very memory hungry" (figure on screen only) |
| Fortnite | past 16GB |

- Over half a dozen games pushed near or over 16GB; the rest of the per-game figures are on screen only.
- Most games still run on 16GB, many with little headroom.

## Hogwarts Legacy, RAM-disk test

| Usable RAM | Average FPS | 1% low | Frame times |
|---|---|---|---|
| 64GB | 110 | 51 (single run) | smooth |
| 32GB | about the same | about the same | similar |
| 16GB | not spoken | not spoken | spikes; "very jarring traversal stutter" over extended play |
| 8GB | dropped | "tanked" | "really bad" |

## Background applications

| Load | RAM |
|---|---|
| Office PC: two Thunderbird instances, several Chrome tabs, Excel, Photoshop, chat programs | 17.8GB before any game |
| Discord while gaming | 400-500MB |
| Chrome, one tab playing 4K YouTube | 1.2-1.5GB |
| Rule of thumb for Discord + a video | add about 2GB to the per-game figures |

- When RAM runs out, Windows moves low-priority programs to the page file; alt-tabbing back to them is then slow.
- An 8GB-VRAM GPU can spill textures into system RAM (e.g. Ratchet & Clank above 14.7GB); lower the settings if so.

## Prices (US$)

| Item | Date | Price |
|---|---|---|
| 16GB DDR5 kit | June 2024 | US$60 |
| Cheap 32GB DDR5 kit | June 2024 | about US$75 (25% more for 100% more capacity) |
| Good 32GB DDR5-6000 kit | June 2024 | about US$90 |
| 64GB DDR5-6000 (2x32GB) | June 2024 | US$180, US$90 more than 32GB |
| Cheapest 16GB DDR4-3200 kit | mid-2017 | about US$150 |
| 32GB DDR4-3200 kit | mid-2017 | at least US$260 |
| Adding 16GB of DDR4-3200 | June 2024 | US$35 |
| 32GB DDR4 kit | June 2024 | as little as US$50; the captions give "$64" for the inflation-adjusted figure, and the comparison it belongs to is garbled |
| Sponsor UGREEN Nexode 160 W charger | June 2024 | 21% smaller than the 140 W model; 140 W from one USB-C port |

## Creator's conclusions

- 32GB is the sweet spot for gaming in 2024 and should be plenty for the foreseeable future, even with reasonable background tasks.
- 64GB is wasted money for gaming; no game tested needs anywhere near it, though 2x32GB makes DDR5-6000 easier to reach.
- 16GB can get by on lower-end systems; higher-end systems want 32GB.
- Buying 32GB of DDR4 at AM4's launch "for the future" was poor advice: buy what you need now and add memory later when it is cheaper.
- On a DDR4 platform with 16GB, adding another 16GB has "a good chance" to smooth frame times in memory-hungry games.

## Relevance to the build

- Bears on `analysis/memory.md` (capacity): supports 32GB for builds B, C and D; Hogwarts Legacy at 22GB is a second game beside Mafia (video 74) that 16GB does not hold.
- Bears on build A's 16GB of DDR4-3200: HUB expects adding 16GB to smooth frame times on 16GB DDR4 systems, but measures no DDR4 here.
  The open item "16GB (2x8) against 32GB of DDR4-3200 on an AM4 X3D with an RX 9070 GRE" stays open.
- The 2x8 single rank vs 4x8 dual rank DDR4 gain is cited from an earlier HUB video, not measured here.
- The 2024 prices predate the 2025-2026 memory crisis (videos 05, 283) and do not apply now.
