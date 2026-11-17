# 24 · X870/X870E roundup (20 boards tested)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** AMD X870/X870E Roundup, 21 Boards Tested
- **URL:** https://www.youtube.com/watch?v=keJHego7neI
- **Date:** 2024-10-19
- **Transcript:** `sources/transcripts/20241019_amd-x870-x870e-roundup-21-boards-tested_keJHego7neI/`

## Test setup

- Antec Flux Pro case.
- CPU: Ryzen 9 9950X running Cinebench 2024 in a loop for 1 hour. Peak PCB temperature with K-type thermocouples, room held at 21°C (not delta-T over ambient).
- Also recorded average clock, Cinebench score, EPS 12V power on some boards, boot time (DDR5-6000 CL30 EXPO, 3-run average), maximum stable DDR5 speed (G.Skill DDR5-8000 kit, 1-hour stress test), ECC support, USB throughput and audio (RightMark).
- BIOS: latest available at test time, all on AGESA 1.2.0.2.
- The spoken intro says 20 boards were tested, despite the "21" in the title.
- Not tested: MSI MEG X870E Godlike (not released), Gigabyte X870 Gaming WiFi 6 (not released), and an Asus ROG Strix X870 gaming board that Asus could not supply (the auto-captions garble its name as "x870 DF gaming WiFi").

**Caption notes:** the auto-captions run stage count and amperage together ("1480 amp power stage"). This note splits them as count x amperage (14x 80A); the creator says "14 80 amp" the same way in video 27. Board names are written in their standard form where the captions garble them (e.g. "orus" = Aorus, "Tai G" = Taichi, "Rog stricks" = ROG Strix).

## VRM and performance results (9950X, 1 h, 21°C)

| Board | Price (US$, Oct 2024) | Vcore VRM | Peak VRM | Avg clock | Cinebench 2024 | Notes |
|---|---|---|---|---|---|---|
| ASRock X870 Pro RS (WiFi) | 200 (210 WiFi) | 14x 80A | 53°C | 5,100 MHz | Captions cut the number ("2,3 3") | Cheapest X870. Half the 12 rear USB ports are USB 2.0; one USB 3.2 Gen 1 port managed only 43 MB/s |
| ASRock X870 Riptide WiFi | 260 | 14x 80A | 54°C | 4,990 MHz | 2,239 | 226 W on the EPS 12V rails. No onboard VRM temperature reporting in the BIOS tested |
| ASRock X870 Steel Legend WiFi | 260 | Same as Riptide | Within 1°C of the Riptide | Near identical to Riptide | Near identical to Riptide | White version of the Riptide |
| ASRock X870E Nova WiFi | 330 | 20x 110A | 50°C | 5,080 MHz | 2,268 | 214 W on the 12V rails; 5 M.2, 5GbE. "One of the better value X870 models" |
| ASRock X870E Taichi / Taichi Lite | 430 / 380 | — | 52°C (HWiNFO onboard sensor: 51°C) | — | — | Lite drops RGB, fancy heatsinks and some tool-less features |
| Asus Prime X870-P WiFi | 250 | 14x 80A | 55°C | — | — | Four PCIe x16-size slots (one x16, rest x1). No onboard VRM reporting |
| Asus TUF Gaming X870-Plus WiFi | 310 | Two more stages than the Prime (amperage not stated) | 55°C | — | — | Boot time 17 s |
| Asus ROG Strix X870-A Gaming WiFi | 370 | — | 58°C | — | Captions cut the number ("2,35") | Power consumption "a little on the high side"; no USB 2.0 on rear I/O |
| Asus ProArt X870E-Creator WiFi | 480 | — | 53°C | — | — | 10GbE, x8/x8 PCIe split |
| Asus ROG Strix X870E-E Gaming WiFi | 500 | 18x 110A | 60°C | — | — | 13 rear USB ports, all Gen 2 or faster |
| Asus ROG Crosshair X870E Hero | 700 | 18x 110A | Not stated ("tested very well") | — | — | 5GbE + 2.5GbE; x8/x8 PCIe 5.0 |
| Asus ROG Strix X870-I Gaming WiFi (ITX) | 450 | 10x 110A | 52°C | — | — | Only X870 ITX board at the time; audio not tested |
| **Gigabyte X870 Eagle WiFi 7** | **220** | **14x 60A** | **76°C** (hottest) | **4,780 MHz** (lowest) | **2,216** (lowest) | 4% slower than the fastest board |
| Gigabyte X870 Gaming X WiFi 7 | 250 | 16x 60A | — | "Good" | "Good" | — |
| Gigabyte X870 Aorus Elite WiFi 7 (ICE) | 275 | 16x 60A | 65°C | 5,040 MHz | 2,315 | Creator thinks it is worth the premium over the Gaming X |
| Gigabyte X870E Aorus Pro | US$20 more than the Elite | 16x 80A | 54°C | — | — | "Not really getting much" over the Elite |
| Gigabyte X870E Aorus Master | 500 | — | 62°C | 5,022 MHz | 2,289 | Only Gigabyte X870 board with ECC |
| MSI Pro X870-P WiFi | 230 | — | "Good" (no number) | — | — | Only board in its price range with 5GbE; only one USB4 port |
| MSI MAG X870 Tomahawk WiFi | 290 | 14x 80A | 54°C (onboard probe matched) | 5,110 MHz | Captions cut the number ("2,36") | "One of the highest scores"; 5GbE |
| MSI MPG X870E Carbon WiFi | 490 | — | 58°C | Captions cut the number ("5,50 MHz") | 2,281 | "One of the best flagship X870 boards" |

### Summary statistics given

| Metric | Value |
|---|---|
| Typical peak VRM range | 50-65°C |
| Average clock across all boards | 4,988 MHz |
| Eagle WiFi 7 vs average / vs best clock | -4% / -6% |
| Clock spread for most boards | within 2% |
| Cinebench spread, best vs worst | 4.5% (most within 2%) |
| Boot time spread, fastest vs slowest | 6 s |
| "Perfectly fine" VRM threshold quoted | under 80°C |

## Memory (DDR5-8000 kit, 1-hour stress test)

| Board | ECC | DDR5-8000 EXPO | Max stable |
|---|---|---|---|
| ASRock X870 Pro RS WiFi | Works | No boot | 7,400 |
| ASRock X870 Riptide WiFi | Works | Fails stress test | 7,600 |
| ASRock X870 Steel Legend WiFi | Works | Boots, fails stress test | 7,600 |
| ASRock X870E Nova WiFi | Works | No boot | 7,400 |
| ASRock X870E Taichi / Lite | Works | No boot | 7,400 |
| Asus Prime X870-P WiFi | Boots, ECC disabled | Pass | 8,000 |
| Asus TUF Gaming X870-Plus WiFi | — | Fail | 7,400 |
| Asus ROG Strix X870-A Gaming WiFi | Boots, ECC not functional | No boot | 7,800 |
| Asus ProArt X870E-Creator WiFi | No | Fail | 7,600 |
| Asus ROG Strix X870E-E Gaming WiFi | No | Pass | 8,000 |
| Asus ROG Crosshair X870E Hero | — | Pass | 8,300 (locked timings) |
| Asus ROG Strix X870-I Gaming WiFi | — | Pass | 8,000 |
| Gigabyte X870 Eagle WiFi 7 | — | Fail | 7,600 |
| Gigabyte X870 Gaming X WiFi 7 | No | Pass | 8,000 |
| Gigabyte X870 Aorus Elite WiFi 7 ICE | No | Fail | 7,600 |
| Gigabyte X870E Aorus Pro | — | Failed multiple times under 1 h | — |
| Gigabyte X870E Aorus Master | Yes | Pass | 8,200 (locked timings) |
| MSI Pro X870-P WiFi | — | Pass | 8,100 |
| MSI MAG X870 Tomahawk WiFi | No (kit will not POST) | Pass | 8,100 |
| MSI MPG X870E Carbon WiFi | Failed ECC test | Pass | 8,100 |

- Just over half of the 20 boards were unstable at DDR5-8000, despite AMD calling DDR5-8000 "ideal" for X870.
- The creator recommends low-latency DDR5-6000 for Zen 4/Zen 5 instead.

## Other prices quoted

| Item | Price (US$, Oct 2024) |
|---|---|
| MSI MAG X670E Tomahawk WiFi (comparison) | 250 |

## Creator's conclusions

- Every board tested passed the VRM test; even the Eagle's 76°C is "far from being an issue".
- Performance differences are small: most boards within 2%, the extreme spread 4.5%.
- The cheapest X870 board costs US$200 (US$210 with WiFi); the boards are well designed but "hideously expensive".
- Value picks named: ASRock X870E Nova WiFi over the Taichi Lite; Gigabyte X870 Aorus Elite over the Asus TUF Gaming X870-Plus and the Aorus Pro; MSI Tomahawk "might represent the best value" at US$290; MSI Carbon and Gigabyte Aorus Master as good flagships.
- The Asus TUF Gaming X870-Plus (US$310) is poor value next to the Nova; the Crosshair Hero is "more about bragging rights".
- X870 premiums only make sense if you need the new features (USB4, etc.).

## Relevance to the build

- X870 starts at US$200-220 (October 2024), well above the B850 picks at US$130-150 (videos 14, 27), for features (USB4, Wi-Fi 7) a 1080p/1440p Ryzen 5 build does not need.
- Even the weakest X870 VRM (Gigabyte Eagle WiFi 7, 76°C) had headroom with a 9950X at 21°C. At 40°C ambient that may approach 95°C (inference: lab temperature plus the ambient difference); the other boards stay well under 85°C.
- Same lab, case and method as videos 14 and 27, so the numbers are directly comparable.
- DDR5-8000 support is unreliable; the build's DDR5-6000 CL30 is the creator's recommendation too.
