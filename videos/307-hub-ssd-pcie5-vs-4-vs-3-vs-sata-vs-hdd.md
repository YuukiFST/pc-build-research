# 307 · SSDs for gaming: PCIe 5.0 vs 4.0 vs 3.0 vs SATA vs HDD, game load times

- **Channel:** Hardware Unboxed
- **Title:** Best SSD for Gaming 2025: PCIe 5.0 vs 4.0 vs 3.0 vs SATA vs HDD
- **URL:** https://www.youtube.com/watch?v=gl8wXT8F3W4
- **Date:** 2025-08-09
- **Duration:** 24 min
- **Transcript:** `sources/transcripts/20250809_best-ssd-for-gaming-2025-pcie-5-0-vs-4-0-vs-3-0-vs_gl8wXT8F3W4/`
- **Caption note:** auto-generated English captions.
  Most load times are shown on charts and only described aloud as percentages; the absolute seconds the creator does not speak are missing here.
  Controller names are garbled ("INOG grit IG566", "Maxio map 122", "SMI SM2256 XT"); the note records the brand and leaves the exact model out where the captions cut it.
- **Disclosure:** the sponsor segment is Thermal Grizzly Duronaut thermal paste.
  Team Group supplied the SSDs on request; the creator says the video is not sponsored by Team Group and that he is not suggesting a Team Group drive.

## Test setup

| Item | Value |
|---|---|
| CPU | Ryzen 7 9800X3D |
| Memory | 32 GB DDR5-6000 |
| GPU | GeForce RTX 5090 |
| M.2 slot | Primary slot, wired to the CPU, up to PCIe 5.0 |
| OS | On a separate drive, so only game storage changes |
| Previous edition | The channel's last SSD gaming test was in 2020 |

## Drives tested

| Drive | Interface | DRAM cache | NAND | Controller | Price (US$, 2025-08) |
|---|---|---|---|---|---|
| Teamgroup T-Force Cardea Z540 2TB | PCIe 5.0 NVMe | Yes | 232-layer TLC | Phison E26 | — |
| Teamgroup T-Force GE Pro 2TB | PCIe 5.0 NVMe | Yes | 232-layer TLC | InnoGrit (the auto-captions cut the model number) | 200 |
| Teamgroup T-Force Cardea A440 2TB | PCIe 4.0 NVMe | Yes | 96-layer TLC | not spoken | 140 |
| Teamgroup T-Force A440 Lite 2TB | PCIe 4.0 NVMe | No | 162-layer TLC | Phison E27T | — |
| Teamgroup MP33 2TB | PCIe 3.0 NVMe | No | TLC | Maxio (the auto-captions cut the model number) | 107 |
| Teamgroup MP33Q 2TB | PCIe 3.0 NVMe | No | QLC | Maxio (same as MP33) | — |
| Teamgroup T-Force M200 2TB | USB 3.2 Gen 2x2, 20 Gb/s (PCIe 4.0 drive inside) | Yes | 96-layer TLC | Phison E16 | — |
| Teamgroup T-Force Vulcan Z 2TB | SATA 6 Gb/s, 2.5-inch | No | TLC | SMI (the auto-captions garble the model) | 92 |
| Teamgroup T-Force Vulcan Z QLC | SATA 6 Gb/s, 2.5-inch | No | QLC | SMI (same as Vulcan Z) | — |
| WD Ultrastar DC HC550 18TB | HDD, 7200 RPM, 512 MB cache | — | — | — | — |
| WD Blue 3TB | HDD, 5400 RPM, 64 MB cache | — | — | — | — |

- Rated sequential read: MP33 1.8 GB/s, GE Pro 14 GB/s.
- Rated sequential write: A440 6.9 GB/s, A440 Lite 6.4 GB/s.
- SLC cache, from other reviews the creator cites: A440 Lite about 48 GB, A440 about 200 GB; the MP33 has more SLC cache than the A440 Lite.

## Game load times

Only the figures spoken aloud; every chart value not read out is missing.

| Game | DirectStorage | Spoken result |
|---|---|---|
| Assassin's Creed Shadows | Yes (SSD in minimum spec) | Small gap between PCIe drives, not tied to their specs; USB slightly slower; Vulcan Z more than 2x slower than the MP33; HDD "quite terrible", with a Ubisoft warning |
| Black Myth: Wukong (first load) | not stated | PCIe 5.0 TLC only 10% faster than PCIe 3.0 QLC; USB 11% slower than the MP33Q; Vulcan Z 36% longer than PCIe 3.0; 5400 RPM HDD unstable, slowed while loading assets |
| Black Myth: Wukong (reload save) | not stated | Much faster for all; small gaps; HDDs perform well |
| Cities: Skylines (large map) | not stated | The only game where SATA loaded faster than PCIe; all PCIe drives about equal; HDDs slower, not crippled |
| Cyberpunk 2077 (reload save) | not stated | No difference between any SSD, SATA and USB included; HDDs up to 3.8x slower |
| F1 25 (load a race) | not stated | Same time on all PCIe drives; SATA 8% slower; HDDs viable |
| Fallout 4 (2015) | No | About 17 s on SSDs, little difference between them; HDD much slower, worst on the first load after boot |
| Indiana Jones and the Great Circle (fast travel) | No | Every PCIe drive under 5 s; USB fine; Vulcan Z 70% longer than the A440; HDD much slower, with seconds of visible pop-in after loading |
| Kingdom Come: Deliverance II (first load) | not stated | Z540 (fastest PCIe 5.0) 15% less time than MP33Q (slowest PCIe 3.0), about 5 s saved; SATA 46% longer than the MP33Q, Vulcan Z QLC the slowest SSD; HDD over 4 minutes, game shows a warning |
| Kingdom Come: Deliverance II (reload save) | not stated | Gaps close except the 5400 RPM HDD; the 7200 RPM HDD was the fastest by about 0.5 s |
| The Last of Us Part II | Yes | No noticeable difference between the six PCIe NVMe drives; USB viable; SATA at least 60% longer; the 18TB HDD about as fast as SATA SSDs, 5400 RPM slower |
| Marvel's Spider-Man 2 (fast travel) | Yes | Any PCIe drive near instant; SATA up to nearly 4x slower in the worst cases, hangs a few seconds |
| Ratchet & Clank: Rift Apart | Yes | PCIe drives load the save in 1.3 s; SATA nearly 5x slower; HDDs much slower; in the portal sequence the GE Pro (Gen5) and MP33 (Gen3) are about equal, while the SATA drive lags and stutters |
| Red Dead Redemption 2 | not stated | No difference between any SSD, PCIe or SATA; HDDs slower |
| Civilization VI | not stated | SATA up to 7% slower than the best PCIe, about 1 s |
| S.T.A.L.K.E.R. 2 | not stated | Drive type does not matter among SSDs; 5400 RPM HDD loaded missing assets |
| Starfield (first load) | not stated | Under 1 s between PCIe 5.0 and 3.0, Gen5 consistently ahead; SATA over 50% slower; HDDs extremely slow |
| Starfield (reload save) | not stated | Gaps shrink; HDD still the exception |

## Steam verify and copy

| Test | Spoken result |
|---|---|
| Verify S.T.A.L.K.E.R. 2 (150 GB, about 1,100 files) | 4% between PCIe 5.0 and 3.0, the 9800X3D is the limit; SATA at least 38% longer; HDDs much slower |
| Verify F1 25 (83 GB, about 36,000 files) | The three PCIe drives with DRAM 8-11% faster than the three without (clearest on A440 vs A440 Lite; the creator says it could be coincidence); SATA 24% slower than the DRAM-less PCIe drives |
| Copy from the tested drive to a PCIe 4.0 SSD | 27% between best and worst PCIe drive (Z540 best on read speed); from SATA at least 5x longer than PCIe to PCIe; HDD an order of magnitude slower, about 8 minutes for a 100 GB game |
| Copy Assassin's Creed (123 GB) onto the tested drive | A440 38% less time than A440 Lite (SLC cache about 200 GB against about 48 GB); MP33 faster than A440 Lite thanks to a larger SLC cache; MP33Q's SLC cache covers almost the whole 123 GB game but four or five games would drop to slow sustained writes; Vulcan Z QLC slower than the 5400 RPM WD Blue; Vulcan Z (TLC) only matched the WD Blue |

## Prices quoted (US$, 2025-08)

| Item | Price |
|---|---|
| Teamgroup Vulcan Z 2TB (SATA) | 92 |
| Teamgroup MP33 2TB (PCIe 3.0) | 107, US$ 15 more than the Vulcan Z |
| Teamgroup A440 2TB (PCIe 4.0) | 140 |
| Teamgroup GE Pro 2TB (PCIe 5.0) | 200 |
| Cheapest 2TB PCIe 5.0 drives | from 170, at least a 40% premium over PCIe 4.0 |
| Crucial BX500 (SATA) to Crucial P3 Plus (PCIe 4.0) | US$ 8 more for the P3 Plus |
| Samsung 990 EVO 2TB | Cheaper than the 870 EVO SATA at the same capacity (prices not spoken) |
| Samsung 870 QVO 8TB (Newegg, cheapest 8TB SATA) | 730 |
| WD Black SN850X 8TB (Newegg; PCIe 4.0, DRAM, TLC) | 600 |

## Creator's conclusions

- Get a PCIe NVMe SSD; for loading and gameplay the PCIe generation barely matters.
- PCIe 5.0 showed only small single-digit gains over PCIe 3.0 in a couple of titles, and PCIe 3.0 holds up even in DirectStorage games.
- PCIe 5.0 "just doesn't make sense for gamers right now"; paying for a PCIe 4.0 drive is worth it only when it costs about 5% more than a PCIe 3.0 one.
- SATA SSDs are still playable but load modern games noticeably slower, 2-4x in a few recent releases, and struggle in edge cases such as the Ratchet & Clank portal scene; they are "right on the edge of being obsolete" and no longer make sense on price.
- Do not game from a hard drive: most new releases list an SSD in the minimum spec, and HDDs show slow loads and asset streaming problems.
- For frequent large copies prefer TLC over QLC, and check SLC cache size and sustained write speed; DRAM and large SLC caches help small and medium writes and are recommended for a single Windows-plus-games drive.

## Relevance to the build

- Answers the open item on Gen5 against Gen4 load times: PCIe 5.0 gains under 1 s to about 5 s (up to 15%) over PCIe 3.0 in the few games where it leads, and nothing in most.
  The builds' Lexar NM790 (PCIe 4.0, `analysis/storage.md`) is not in the test; that it loads games like the tested PCIe 4.0 drives is inference.
- The NM790 has no DRAM cache (HMB, per sheet 01). The only DRAM effect here is 8-11% in one Steam verify of 36,000 small files; no game load showed it.
- SLC cache size decided the 123 GB copy test (A440 Lite, DRAM-less with about 48 GB of SLC cache, 38% slower than the A440). The NM790's SLC cache size is not measured in the video.
- Leaves open: SSD temperatures, throttling and any test in a hot room; every run used one high-end PC at an unstated ambient.
