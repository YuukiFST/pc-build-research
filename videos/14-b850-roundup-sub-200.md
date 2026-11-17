# 14 · B850 roundup under US$200 (23 boards)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** AMD B850 Motherboard Roundup: Sub $200 Models
- **URL:** https://www.youtube.com/watch?v=hLMTT7-rfeM
- **Date:** 2025-08-25
- **Transcript:** `sources/transcripts/20250825_amd-b850-motherboard-roundup-sub-200-models_hLMTT7-rfeM/`

## Test setup

- Antec Flux Pro case.
- CPU: Ryzen 9 9950X running Cinebench 2024 in a loop for 1 hour. Peak PCB temperature with K-type thermocouples, ambient held at 21°C.
- Also recorded average clock, total wall power and Cinebench score.
- Memory: G.Skill DDR5-6000 CL30, DDR5-6000 CL26 and DDR5-8000.
- **AMD ended B650 chipset production. B850 replaces it.**

## VRM results (9950X, 1 h, 21°C ambient)

| Board | Price (US$) | Vcore VRM | Peak VRM | Verdict |
|---|---|---|---|---|
| **ASRock B850 Pro RS** | 180 | 14x 80A | **54°C** | Best result |
| ASRock B850 Live Mixer WiFi | 190 | 14x 80A | 57°C | Pass; Wi-Fi 7 |
| ASRock B850 Riptide WiFi | 200 | 14x 80A | Top | Pass; Wi-Fi 7 |
| **ASRock B850 Pro-A** | **140** | **14x 80A** | Top | **Best value ATX** |
| Gigabyte B850 Gaming X WiFi 6E | — | 12x 60A | Top | Pass |
| Gigabyte B850M Gaming X WiFi 6E | 160 | 10x 60A | Top | Pass; no power limit |
| ASRock B850I Lightning WiFi (ITX) | 200 | — | 65°C | Pass; cheapest B850 ITX |
| Gigabyte B850M Aorus Elite WiFi 6E ICE | 185 | 12x 60A | 68°C | Pass |
| ASRock B850M Riptide WiFi | 170 | 12x 60A | — | Pass; Wi-Fi 7 |
| ASRock B850M Steel Legend WiFi | 180 | 12x 60A | — | Pass; white version of the Riptide |
| MSI Pro B850M-P WiFi | 160 | 7 discrete phases | 76°C | 140 W limit, 4.4 GHz average clock. Without the limit it hits **121°C**. The Aorus Elite ICE is 16% faster. |
| MSI Pro B850M-A WiFi | 180 | 8x 80A | 77°C | Pass with no limit |
| **ASRock B850M Pro RS** | **150** | 8x 50A | **77°C** | Pass with no limit |
| ASRock B850M Pro-A | 140 | 8x 50A | — | Same board as the Pro RS without the larger heatsinks |
| Gigabyte B850M DS3H | 150 | 8x 60A | — | Fixed 170 W limit, not adjustable |
| MSI B850 Gaming Plus WiFi | 190 | Discrete | 82°C | 5°C above the Pro B850M-A |
| Gigabyte B850 Eagle WiFi 6E | 165 | 8x 60A | 83°C | No limit; gigabit LAN |
| Gigabyte B850 Gaming WiFi 6 | 160 | 6x 60A | 85°C | **Avoid**: 150 W limit and still 85°C |
| ASRock B850M-X / B850M-X R2.0 | 110 / 130 | 6x 50A | — | **Avoid for Ryzen 9**; fine for Ryzen 5/7 at US$110 |
| Gigabyte B850M Eagle WiFi 6E | 165 | 8x 60A | **91°C** | Poor: 170 W limit and still 91°C |
| **Asus Prime B850 Plus WiFi** | about 180 (est.) | Discrete | **110°C** | **Avoid** |
| **Asus Prime B850M-K** | about 150 (est.) | 4 doubled discrete phases | **128°C** | **Avoid**; passed 100°C within minutes |

## Memory and boot

- DDR5-6000 CL30 and DDR5-6000 CL26: worked on every board.
- DDR5-8000: **failed to POST** on ASRock B850M-X, B850M-X R2.0, Asus Prime B850M-K and Asus Prime B850 Plus WiFi.
- Boot between 20 and 28 s (average of 3 runs) on all boards.

## Creator's conclusions

- Under US$200, Asus only has bad B850 boards. Asus refused to sample the Prime line.
- Best value: **ASRock B850 Pro-A (US$140)**, exceptional VRM, no Wi-Fi.
- mATX with Wi-Fi: Gigabyte B850M Gaming X WiFi 6E (160) → ASRock B850M Riptide WiFi (170, Wi-Fi 7) → MSI Pro B850M-A WiFi (180).
- mATX at US$180: MSI Pro B850M-A WiFi, Gigabyte B850M Aorus Elite ICE and ASRock B850M Riptide WiFi are a tie.
- ATX above that: ASRock B850 Pro RS or Gigabyte B850 Gaming X WiFi 6E.
- With a Ryzen 5 or Ryzen 7, performance is practically the same on every board. Differences show with a Ryzen 9.

## Relevance to the build

- **Tests run at 21°C ambient. At 40°C, boards already at 85-91°C may pass 100°C.** Prefer boards that stay under about 80°C.
- B850 is the default going forward, since B650 is out of production.
