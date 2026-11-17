# 70 · Ancient Gameplays: 8GB vs 16GB vs 32GB vs 48GB vs 64GB RAM (2026)

- **Channel:** Ancient Gameplays
- **Title:** 8GB vs 16GB vs 32GB vs 48GB vs 64GB RAM | How much RAM do you REALLY NEED in 2026?
- **URL:** https://www.youtube.com/watch?v=rdasOckZYLs
- **Date:** 2026-04-17
- **Duration:** 17 min
- **Transcript:** `sources/transcripts/20260417_8gb-vs-16gb-vs-32gb-vs-48gb-vs-64gb-ram-how-much-r_rdasOckZYLs/`.
  Fetched with `--lang en` (track `en`, not `en-orig`).
  The text still reads as auto-generated: it keeps disfluencies, repeated words, "[music]" tags and garbled names (see the notes below), so treat names and numbers with the usual auto-caption caution.

## Context

- Capacity scaling test: 8, 16, 32, 48 and 64 GB of DDR5, each in two scenarios, "game only" and "game + apps" (11 browser tabs plus Discord).
- Most results are on-screen charts; only the numbers spoken aloud are recorded here. Per-game FPS for most titles is not spoken.
- Sponsor segment (software keys) recorded only in the last table, for completeness.

## Test setup

| Item | Spoken detail |
|---|---|
| CPU | Not stated in the audio |
| GPU | RTX 5070, 12 GB VRAM, chosen on purpose so 4K overflows VRAM into system RAM |
| SSD | "Normal" PCIe 4.0 NVMe, "I believe it's the Kingston NV3 or something like that" |
| Resolutions | 1440p and 4K named in the audio (1440p named for CS2; 4K for most games). 1080p is not mentioned |
| RAM speed / timings | 6000 MT/s, 36-36-36-36 for every kit, subtimings manually tweaked to match |

| Capacity | Kit layout |
|---|---|
| 8 GB | 1 × 8 GB (no 4 GB desktop DDR5 sticks exist), so single channel (inference: one stick = single channel) |
| 16 GB | 2 × 8 GB |
| 32 GB | 2 × 16 GB |
| 48 GB | 2 × 24 GB |
| 64 GB | 4 × 16 GB |

## Results per game (spoken)

| Game | Resolution | 8 GB | 16 GB | 32 / 48 / 64 GB |
|---|---|---|---|---|
| First game, captions say "our creators" (title garbled; the auto-captions do not give a recognisable game name) | Lower res (not named) | About the same average FPS, consistently lower 1% lows, worse with apps | Runs well | Runs well |
| Same game | 4K | Slightly lower, only with apps | Slightly lower, only with apps | Normal |
| Counter-Strike 2 | Lower res (not named) | "Perfectly enjoyable" | Within margin of error of 32/48 | 64 GB (4 sticks) outlier: higher averages, "considerably higher" 1% lows, game only |
| Counter-Strike 2 | 1440p | Basically the same as the others (GPU-bound) | Same | Same |
| Battlefield 6 (bots, CPU test V2 map) | Lower res (not named) | Usable but stutters: 1% lows **70 FPS** vs the usual **90 FPS**; with apps, a stutter down to **34 FPS**; browser closed tabs to save memory | Normal (about 90 FPS 1% lows) | Normal (about 90 FPS 1% lows) |
| Battlefield 6 | 4K | Within margin of error | Same | Same |
| Crimson Desert | Lower res (not named) | "More than enough", minimal stutters | Normal | 64 GB oddly worse than 32/48 GB: only **105 FPS** after several retests and reboots |
| Crimson Desert | 4K | "Extremely well" (GPU-bound) | Same | Same |
| Death Stranding 2 | Both | Does not load (creator guesses DirectStorage) | Same numbers as 32+ | Same |
| Need for Speed, captions say "Underground" (Frostbite; probably Need for Speed Unbound, inference) | Lower res (not named) | Usable, big stutters when loading new map areas | "Quite acceptable" | Completely fine |
| Same game | 4K | Crashed with apps (system allocating RAM to cover missing VRAM) | Stuttered "quite a lot" with apps | As expected; creator: 32 GB is the minimum here with apps on a 12 GB card |
| Fortnite | Lower res (not named) | Worse than the rest | Normal | Same; 48 GB dipped to **125 FPS** average game only vs about **131 FPS** with apps, called a small deviation |
| Fortnite | 4K | Worse game only; with apps a huge stutter, 1% lows of **1 FPS** | Fine | Fine; bigger kits slightly higher 1% lows |
| PUBG | 1440p and 4K | No issues | No difference | No difference |
| Resident Evil Requiem (RT, heavy VRAM) | Both | 1% lows "extremely low" in both scenarios | 1% lows messy | 1% lows messy even on big kits; RTX 5070 VRAM-bound at 4K |
| Romeo is a Dead Man (UE5) | Lower res (not named) | "Outstandingly well" | — | Bigger kits only about **2 FPS** more than 8 GB |
| Romeo is a Dead Man | 4K | Averages and 1% lows about the same | Same | Same |
| Spider-Man 2 | Lower res (not named) | Does not load | Fine, even with apps | Fine |
| Spider-Man 2 | 4K | Does not load | 1% lows drop (VRAM) | 1% lows drop in all configurations |
| The Last of Us Part II | Both | Does not launch | Completely fine | Completely fine |

Notes on the captions:

- In the Need for Speed 4K segment the audio says "RTX 3070"; the rest of the video uses the RTX 5070, so this is likely a slip of the tongue (inference). Not corrected in the table.
- The first game's name is garbled ("our creators"); not guessed.

## Averages across games (spoken)

| Capacity | Result |
|---|---|
| 8 GB | "Considerably lower", partly because Death Stranding 2, Spider-Man 2 and The Last of Us Part II did not launch |
| 16 GB | Same as larger kits; only one game had slightly lower FPS at 16 GB (not named in the closing) |
| 32 / 48 / 64 GB | Same as each other, minor deviations |

## Sponsor (GBGMall, not hardware evidence)

| Item | Price |
|---|---|
| Windows 11 key with code SKG | US$25 (30% off code), April 2026 |
| Windows 10 key | US$15, April 2026 |

## Creator's conclusions

- At equal frequency and timings, capacity barely matters from 16 GB up: 16, 32, 48 and 64 GB perform about the same.
- 8 GB runs many games surprisingly well (Crimson Desert, PUBG, Romeo is a Dead Man) but three Sony titles do not launch and Frostbite games stutter; 8 GB is not recommended.
- 16 GB of DDR5 "will suffice in most case scenarios" if the PC has an NVMe and a not-ancient CPU.
- 32 GB is "definitely" the 2026 sweet spot: likely smoother after an hour of play, more so with a lower-end CPU and disk.
- The one case where 32 GB is the minimum: 4K, a 12 GB card, apps open (Need for Speed).
- More RAM is never worse; productivity and ML work need capacity.

## Relevance to the build

- **16 GB vs 32 GB DDR5:** at 6000 MT/s with matched timings, 16 GB (2 × 8 GB) matches 32 GB in every spoken result except Need for Speed at 4K with apps. With 32 GB DDR5 from US$400 in Jul 2026 (video 22) and about US$350 in Dec 2025 (video 74), 16 GB is a defensible cost cut for a 1080p/1440p gaming-only build, with an upgrade to 32 GB later (inference).
- **Caveat on the test:** these are short benchmark runs; the creator himself expects 32 GB to be smoother after long sessions with apps open. A user who keeps a browser and Discord open while gaming leans toward 32 GB (inference).
- **12 GB GPUs:** RAM capacity matters more when VRAM overflows. The user plays 1080p/1440p, where the video shows no 16 GB penalty; a 12 GB card at 1440p in VRAM-heavy RT titles (Resident Evil Requiem) suffers anyway, regardless of RAM (inference from the 4K results).
- **8 GB is out:** Death Stranding 2, Spider-Man 2 and The Last of Us Part II do not launch; Battlefield 6 drops 1% lows from 90 to 70 FPS (34 FPS with apps).
- **Two sticks, not four:** the 4 × 16 GB kit was the only odd result (better in CS2, worse in Crimson Desert at 105 FPS). Two sticks remain the safe choice for AM5 at 6000 MT/s (general knowledge).
- **Timings note:** all kits ran CL36, looser than the build's CL30 target; the capacity comparison still holds, the absolute numbers are not comparable to CL30 results (inference).
- **AM4 / DDR4 alternative:** the video tests DDR5 only; the 16 GB conclusion for DDR4 is not tested here.
- **NVMe matters:** the creator ties 16 GB being fine to a fast NVMe (his was a PCIe 4.0 budget drive, about Kingston NV3 class), which the build already has (inference).
