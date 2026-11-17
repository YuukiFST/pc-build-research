# 27 · B850 roundup part two: 47 boards tested

- **Channel:** Hardware Unboxed (Steve)
- **Title:** 47 AMD B850 Motherboards Tested - Nearly Every Board!
- **URL:** https://www.youtube.com/watch?v=CFqd7lnXlIk
- **Date:** 2025-11-06
- **Transcript:** `sources/transcripts/20251106_47-amd-b850-motherboards-tested-nearly-every-board_CFqd7lnXlIk/`

## Test setup

- Part two of video 14: 23 boards were covered there (sub-US$200), 24 more here, for 47 unique boards (about 50 counting WiFi and non-WiFi variants).
- Antec Flux Pro case, room held at 21°C (not delta-T over ambient), peak PCB temperature with K-type thermocouples.
- CPU: Ryzen 9 9950X (170 W) running Cinebench 2024 in a loop for 1 hour, then a 10-minute Cinebench loop for the score.
- Pass criteria: no CPU throttling and peak VRM under 100°C.
- Sponsored segment: MSI QD-OLED monitors (not part of the evidence).

**Caption notes:** the auto-captions run stage count and amperage together ("1480 amp", "1680 amp"); this note splits them as count x amperage, as the creator says them elsewhere ("14 80 amp"). They also render "x16" as "x6". Board names are written in standard form where the captions garble them ("Orus" = Aorus, "Stricks" = Strix, "Motor/Motorfi" = Mortar).

## New boards in part two: features and prices

| Board | Price (US$, Nov 2025) | Vcore VRM | PCB layers | Notes |
|---|---|---|---|---|
| ASRock B850 Challenger WiFi | Not known at first ("under 200"); later "set to cost 180" | 12x 50A | — | Black or white (ASRock's first all-white board). 2 M.2, two PCIe x1 slots, Wi-Fi 7, 2.5GbE. The creator calls it "B850", not "B850M" |
| ASRock B850 Steel Legend WiFi (ATX) | 210 | Captions cut the stage count ("140 amp power stages") | 8 | ASRock's only B850 above US$200; 4 M.2, Wi-Fi 7, 2.5GbE |
| Asus B850 Max Gaming WiFi W | 180 (dropped) | Discrete MOSFETs | 6 | Wi-Fi 6E, 2.5GbE, 4 PCIe x16-size slots |
| Asus TUF Gaming B850M-Plus WiFi | 210 | 14x 80A | 8 | US$30 more than the Gigabyte B850M Aorus Elite WiFi 6E ICE. Captions say "Wi-Fi 6" |
| Asus TUF Gaming B850-Plus WiFi | 220 (US$10 more than the mATX) | 14x 80A | 8 | US$10 more than the ASRock Steel Legend |
| Asus ROG Strix B850-A Gaming WiFi | 230 | 14x 80A | 8 | White |
| Asus ROG Strix B850-F Gaming WiFi | 245-250 (US$15-20 more than the B850-A) | 16x 80A | 8 | — |
| Asus ROG Strix B850-E Gaming WiFi | 500 (US); AU$600 in Australia, which the creator converts to "at least 420" | 16x 90A | — | Single USB4 port, Wi-Fi 7, 5GbE. "Stupidly priced"; buy X870 instead |
| Asus ROG Strix B850-I Gaming WiFi (ITX) | 350 | 10x 90A | 10 | B850-E costs about 20% more in Australia |
| Gigabyte B850 Aorus Elite WiFi 7 ICE | 200 temporarily; normally about 240 | 14x 60A | — | Wi-Fi 7, 2.5GbE |
| Gigabyte B850I Aorus Pro (ITX) | 310 | 8x 80A | 10 | Weakest I/O of the ITX boards |
| Gigabyte B850 AI Top | 320 | 16x 110A | — | Dual 10GbE, Wi-Fi 7 |
| MSI Pro B850-P WiFi | 200 | Six-phase discrete MOSFETs (the auto-captions garble the maker's name) | — | Wi-Fi 7, 5GbE. "Pretty weak offering" |
| MSI B850M Gaming Plus WiFi | Not known | 8x 60A | 6 | Wi-Fi 7, 5GbE |
| MSI B850M Gaming Plus WiFi 6E | Not stated | Discrete MOSFETs | — | A different, downgraded board: one x16 slot, 2.5GbE |
| MSI B850 Tomahawk WiFi (non-Max) | Not known | 14x 80A | 6 | Unreleased at the time |
| MSI MAG B850 Tomahawk Max WiFi | 210 | 14x 80A | 8 | Wi-Fi 7, 5GbE, 2x PCIe 5.0 M.2 |
| MSI MAG B850M Mortar WiFi | 230 | 12x 60A | 8 | US$40 more than the Gigabyte B850M Aorus Elite ICE |
| MSI MPG B850 Edge Ti WiFi | 220 | — | — | Single 5GbE; weak I/O |
| MSI MPG B850I Edge Ti WiFi (ITX) | 290 | 8x 90A | 10 | **Flaw:** the fan-cooled primary M.2 heatsink does not touch the SSD controller |
| MSI B850M Power | 260 | 12x 60A | 8 | Two DIMM slots, memory-overclocking board |
| Sapphire Pulse B850M WiFi | About 140 (expected; not on sale yet) | 7x 60A | — | Wi-Fi 6, 2.5GbE; only 2 USB 3.2 on rear I/O |
| Sapphire Pure B850A WiFi 7 | About 190 (expected) | 12x 55A | 6 | Wi-Fi 7, 2.5GbE |
| NZXT N7 B850 | Not known; creator expects at least 200 | 16x 80A | 8 | Made by ASRock. Plastic shroud covers the 2nd/3rd M.2 and the VRM heatsinks |

### Other prices quoted

| Item | Price (US$, Nov 2025) |
|---|---|
| Intel X540 10GbE card | from 55; most from about 80 |
| TP-Link TX401 10GbE card | about 80 |
| ASRock X870 Taichi Creator | 320 |

## VRM results (9950X, 1 h, 21°C)

The creator only gives individual temperatures for the winner and for boards that failed or ran hot.

| Board | Power limit | Peak VRM | Verdict |
|---|---|---|---|
| Gigabyte B850 AI Top | None | **52°C** | Best of 47 ("a trivial win") |
| **ASRock B850 Challenger WiFi** | None | **70°C** | Good; "much better equipped" than the Asus Max Gaming |
| Sapphire Pulse B850M WiFi | **150 W hard limit** (cannot be removed) | 70°C at 150 W | **Avoid**: cannot run a 9950X at stock |
| **MSI Pro B850M-P WiFi** | 140 W (removable) | **Over 120°C** without the limit | **Avoid**: discrete MOSFETs |
| Gigabyte B850M DS3H | 170 W hard limit | — | Fail (power limited) |
| ASRock entry boards (the auto-captions garble the names as "B850 MA" and "B850 MX") | 160 W hard limit | — | Fail for 170 W CPUs; fine for 120 W or lower parts |
| Gigabyte B850 Gaming WiFi 6 | 150 W | — | Fail (power limited) |
| **Gigabyte B850M Eagle WiFi 6E** | 170 W | "Ran very hot" | **Avoid** |
| Asus B850 Max Gaming WiFi W | None | **Over 100°C** | **Avoid** |
| Asus Prime B850-Plus WiFi | None | **Over 100°C** | **Avoid** |
| Asus Prime B850M-K | None | **Over 100°C** | **Avoid** |
| ASRock B850 Pro-A | None | — | "Can handle the 9950X with ease" |
| ASRock B850M Pro RS | None | — | "Works perfectly well even with the 9950X" |

### Summary statistics given

| Metric | Value |
|---|---|
| Boards that passed under 80°C | over 30 |
| Boards that passed between 80 and 90°C | 5 |
| Score spread among boards that did not fail or run hot | 5% (run-to-run variance is "at least a few %") |
| Lowest power limit in the test | 140 W (MSI Pro B850M-P WiFi) |
| Asus discrete-MOSFET B850 price band | US$150-180 |

With a 120 W or lower CPU, every board gives the same performance, since the lowest limit (140 W) is above that.

## Creator's recommendations (November 2025 prices)

| Segment | Pick | Price (US$) |
|---|---|---|
| Best value overall | **ASRock B850M Pro RS** | **130** |
| Next best mATX | Gigabyte B850M Gaming X WiFi 6E | 165 |
| Next best mATX | MSI Pro B850M-A WiFi (Wi-Fi 7, 5GbE, 4 more USB 3.2); "MSI has Gigabyte beat" | 170 |
| ATX around 200 | **MSI MAG B850 Tomahawk Max WiFi**; Asus TUF B850-Plus and ASRock B850 Steel Legend also "very good" | 210 |
| mATX around 200 | ASRock B850M Steel Legend WiFi, "the obvious choice" | 180 (on sale at 140) |
| mATX around 200 | Gigabyte B850M Aorus Elite WiFi 6E ICE (white builds) | 190 |
| mATX around 200 | Asus TUF Gaming B850M-Plus WiFi | 210 |
| mATX around 200 | MSI MAG B850M Mortar WiFi, "a bit too expensive" | 230 |
| ITX | ASRock B850I Lightning WiFi, best ITX value and best VRM thermals of the ITX boards | 200 |
| ITX with 5GbE | MSI MPG B850I Edge Ti WiFi | 290 |
| Extreme B850 | Gigabyte B850 AI Top (dual 10GbE) | 320 |

- **ASRock caveat:** the creator would "only recommend the ASRock AM5 motherboards if you know you're never going to use an X3D CPU". It is unclear whether the X3D failures are fixed, and there are reports of other CPUs dying too: "a real big mess at the moment".
- Above about US$300, X870E boards with USB4 become the better buy.
- An X870/X870E roundup update is planned for December 2025.

## Relevance to the build

- **Confirms video 14 on VRM:** the ASRock B850M Pro RS and B850 Pro-A handle a 9950X without limits; the Pro RS is now US$130 (was US$150 in video 14) and is the creator's best-value B850.
- **Confirms the avoid list:** Gigabyte B850M Eagle WiFi 6E (170 W limit, very hot), Asus Prime B850-Plus WiFi and B850M-K (over 100°C), MSI Pro B850M-P WiFi, Gigabyte B850 Gaming WiFi 6. New avoids: Asus B850 Max Gaming WiFi W and Sapphire Pulse B850M WiFi.
- **New vs video 14:** ASRock's entry B850M-X class boards have a 160 W hard limit. Video 14 said "avoid for Ryzen 9" with no limit mentioned. Irrelevant for a Ryzen 5 7500F/7600 (65 W class).
- The Gigabyte B850 Eagle WiFi 6E (ATX, 83°C in video 14) is not discussed individually here.
- **ASRock B850 Challenger WiFi:** first thermal data, 70°C with no limit, but at an expected US$180. The creator calls it the "B850" Challenger with two full-length x16 slots; whether it is the same board as video 21's "B850M Challenger WiFi" at US$130 is not established by this transcript.
- **Disagreement on ASRock and X3D:** video 21 believes BIOS 3.50+ fixed the X3D failures; this video (November 2025) says it is unclear and that other CPUs are reported dying too. It matters if the upgrade path includes an X3D chip.
- At 40°C ambient, the 30+ boards under 80°C keep a margin; the 5 boards at 80-90°C may near 100°C with a Ryzen 9 (inference). With a Ryzen 5 the load is far lower.
