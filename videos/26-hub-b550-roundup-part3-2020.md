# 26 · B550 VRM roundup part 3, US$180-300 ATX (August 2020)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** All Boards Tested B550 Roundup, Part 3 $180 - $300
- **URL:** https://www.youtube.com/watch?v=JxczZChFaZI
- **Date:** 2020-08-26
- **Transcript:** `sources/transcripts/20200826_all-boards-tested-b550-roundup-part-3-180-300_JxczZChFaZI/`

Part 3 of the B550 VRM series (part 1 is video 25; part 2, US$140-170, is not in this repo).
The video closes with a chart of all **24 B550 boards** tested so far, shown on screen; per-board values for that chart are not narrated, so they are not in the transcript.

## Test setup

- Same system and method as video 25: Corsair Obsidian 500D, H150i RGB Pro XT 360 mm, RM850X, 32 GB DDR4-3200, **21°C room**, K-type thermocouples, peak rear PCB temperature, latest BIOS at the time, hour-long Blender stress test.

| Config | CPU | CPU load |
|---|---|---|
| 1 | Ryzen 7 3700X, stock | about 85-90 W |
| 2 | Ryzen 9 3900X, stock (XMP only) | up to 140 W |
| 3 | Ryzen 9 3950X, stock | about 140 W, lower voltage so slightly more current |
| 4 | Ryzen 9 3950X, 4.3 GHz at 1.375 V | up to 200 W |

The intro price range is cut by the auto-captions ("from 180 right up to us"); the title says US$180-300.

## Boards and prices (US$, August 2020)

| Board | Price | VCore VRM (as narrated) | Cooling / notes |
|---|---|---|---|
| Gigabyte B550 Aorus Pro | US$180 | 12x 50 A Vishay power stages (part number garbled in captions), 6 signals doubled by ISL6617A | Real finned heatsink plus block, direct-touch copper heat pipe, high-quality pads; inductors spread out |
| MSI B550 Tomahawk | US$180 | 5 phases, 2x 60 A power stages each (part number garbled in captions), two inductors per phase; X570 Tomahawk minus one phase | Big heatsink, slow to heat-soak; only three USB-A on the I/O panel; 1 GbE plus 2.5 GbE |
| ASRock B550 Extreme4 | US$185 | Renesas controller, 6 signals doubled by ISL6617A, one Vishay 50 A stage per phase (part number garbled in captions) | Small aluminium blocks, one mostly under plastic. Same board as the B550 Steel Legend |
| Asus ROG Strix B550-F Gaming | US$190 (US$210 Wi-Fi 6) | 4 signals, each driving three 50 A Vishay stages: 12x 50 A (part number garbled in captions) | Copied from the Asus TUF Gaming X570-Plus, which costs US$175 without Wi-Fi; heatsinks also cool the inductors |
| MSI B550 Gaming Edge WiFi | US$190 | Same as the Tomahawk | More fins; Wi-Fi 6 + 2.5 GbE |
| MSI B550 Gaming Carbon WiFi | US$220 | 12 phases: IR35201 + 6x IR3599 doublers, each driving two Infineon 60 A stages (part number garbled in captions), one inductor each | Heatsink similar to the Gaming Edge |
| ASRock B550 PG Velocita | US$220 | Same as the Extreme4 | Slightly better cooling; not tested |
| Gigabyte B550 Vision D | US$260 | Same as the Aorus Pro | Slab heatsink, same heat pipe and pads; two 1 GbE ports, no 2.5 GbE |
| Asus ROG Strix B550-E Gaming | US$280 | 14x 70 A (two more stages than the F); controller and stage part numbers garbled in captions | Same cooling as the F |
| Gigabyte B550 Aorus Master | US$280 | Infineon 16-phase controller, no doublers; 14x Infineon 70 A stages (exact part suffix garbled in captions) | Two finned heatsinks with a heat pipe. The creator says the "equivalent X570" board costs US$700 |
| ASRock B550 Taichi | US$300 | 14 phases with doublers, 50 A stages | Two aluminium blocks with a heat pipe, one under plastic |

The creator spent over US$2,000 of Patreon money on ASRock boards because ASRock blacklisted the channel.

## Results: peak VRM temperature (°C, 21°C room)

Only these values are narrated; the per-board bars are on screen only.

| Test | Group range | Named boards |
|---|---|---|
| 3700X | all pass easily | Gaming Carbon WiFi hottest, **41**; Gaming Edge WiFi **34** |
| 3900X stock | most **45-47** | Aorus Master best, **37**; Carbon still hotter than the Edge |
| 3950X stock | most **47-49** | Vision D and Gaming Carbon WiFi hottest, **50**; Gaming Edge and Aorus Master standouts |
| 3950X 4.3 GHz (200 W) | almost all **58-62** | Aorus Master **46** |

Cross-series comparisons from the 24-board chart:

| Comparison | Narrated gap |
|---|---|
| Gigabyte B550 Aorus Elite vs Aorus Pro, 3900X | Pro 7°C cooler (same VRM components) |
| Gigabyte B550 Aorus Elite vs Aorus Pro, 3950X OC | Pro 17°C cooler |
| Gigabyte B550 Vision D vs Aorus Pro, 3900X | Vision D 1°C hotter |
| MSI B550-A Pro (cheaper, from part 2) | handles the 3950X OC; no number narrated |

- Carbon vs Edge: retested twice with the same result; MSI ran its own tests and confirmed the Carbon runs hotter.
- Creator's reason for the Elite/Pro gap: the Elite packs its inductors tightly, the Pro spreads them out; neither actively cools the inductors; the Pro also has better pads, finned heatsinks and a heat pipe.

## Creator's conclusions

- No duds above US$180, but some boards are poor value.
- **Avoid:** MSI B550 Gaming Carbon WiFi (Edge is better and US$30 cheaper), ASRock B550 Taichi (too expensive), Asus ROG Strix B550-E Gaming (the F Gaming is the Asus pick).
- MSI B550 Tomahawk: nice quality, but disappointing I/O; he prefers the Gaming Edge WiFi.
- Gigabyte B550 Aorus Pro: "looks to be a great value board at US$180".
- You do not need to spend near US$200 for a 3950X overclock (MSI B550-A Pro handles it).
- Layout and cooling matter as much as VRM components.
- An ITX roundup is promised.

## Relevance to the build

- Every board here runs a 140 W Ryzen 9 at 45-50°C in a 21°C room; adding the ~19°C gap to a 40°C room still lands near 64-69°C (inference). For a 5700X3D (~142 W package cap, general knowledge) these boards are overkill.
- The value picks for the AM4 option sit lower in the range: Tomahawk, Gaming Edge WiFi or Aorus Pro at US$180 in 2020, or the Micro-ATX boards in video 25.
- Skip the Aorus Elite (ATX) in a hot room: same parts as the Pro but 7°C hotter at Ryzen 9 stock and 17°C hotter overclocked.
- 2020 US prices and BIOS: check current Brazilian prices, and that the board ships with or can flash a BIOS supporting Ryzen 5000 X3D.
