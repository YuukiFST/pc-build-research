# 46 · Z890 roundup: 50 boards tested

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Intel Z890 Motherboard Roundup, 50 Boards Tested!
- **URL:** https://www.youtube.com/watch?v=GxzMtPmjG_M
- **Date:** 2025-01-28
- **Duration:** 55 min
- **Transcript:** `sources/transcripts/20250128_intel-z890-motherboard-roundup-50-boards-tested_GxzMtPmjG_M/`

## Why this note exists

The build is AM5 (Ryzen 5 7500F/7600 on an ASRock B850).
Intel LGA1851 is treated as a dead-end socket (video 19), so this video is kept as a reference on what an Intel Core Ultra 200S platform costs in boards, not as a candidate.

## Test setup

- About 50 Z890 boards (some are WiFi and non-WiFi variants of the same board); about a day of testing per board.
- Two identical test systems, cross-referenced, supplied by Thermaltake: CTE E550 TG mid-tower, Toughpower iRGB Plus 1650 W Titanium PSU, TH420 V2 ARGB Sync 420 mm AIO, 32 GB Toughram XG RGB DDR5.
- CPU: two retail Core Ultra 9 285K, cross-checked against each other.
- Load: Cinebench 2024 looped for 1 hour; peak PCB temperature (rear of the board) with K-type thermocouples.
- Room held at 21°C (not delta-T over ambient), with a thermocouple next to each system.
- Score: right after the 1-hour run, a 10-minute Cinebench loop run three times and averaged (VRM at peak temperature).
- Pass criteria: no CPU frequency throttling and no board over 100°C.
- **Power limits:** the creator does not state any power-limit setting or per-board limit in the narration.
- Chipset temperature is read from HWiNFO, not thermocouples; the creator says he cannot be sure of its accuracy.
- MSI MEG Z890 Godlike was not ready and not tested; a Gigabyte creator board with dual Thunderbolt 5 and dual 10GbE was also not ready (the auto-captions garble its name as "aod").

**Caption notes:**
- As in video 27, stage count and amperage run together in the captions ("1680 amp", "1460 amp"); this note splits them as count x amperage where the split is unambiguous.
  Where it is not, the cell says so.
- Per-board VRM temperatures, P-core frequencies, chipset temperatures, scores and boot times are shown on charts only; the narration gives no per-board values except the ones in the tables below.
  This note does not invent them.

## Boards: price and Vcore VRM (US$, January 2025)

### Asus

| Board | Price (US$) | Vcore VRM | Notes |
|---|---|---|---|
| Prime Z890M-Plus WiFi | 230 | 10x 80A | Cheapest Asus; "very basic"; Wi-Fi 7, 2.5GbE, 3 M.2, 8 rear USB |
| Prime Z890-P WiFi | 240 (US$10 more) | 14x 80A | Cheapest Asus ATX; 4 M.2; rear I/O "very disappointing given the price" |
| Z890 Ayw Gaming WiFi W | 250 | Auto-captions garble the count ("128m power stages"); creator says "slightly downgraded" from the Prime Z890-P | White; only Wi-Fi 6; heatsinks on all M.2. Name as captioned ("a YW gaming"); creator calls it an "odd name" |
| TUF Gaming Z890-Pro WiFi | 290 | 16x 80A | Silver/white; 5 PCIe, 4 M.2, Wi-Fi 7, 2.5GbE, 2x Thunderbolt 4, no USB 2.0 |
| TUF Gaming Z890-Plus WiFi | 290 | Same board as the TUF Pro | Black version; different M.2 heatsinks |
| ROG Strix Z890-A Gaming WiFi | 370 ("almost 30% jump") | 16x 90A | 5 M.2, Wi-Fi 7, 2.5GbE, 8x 10 Gbps USB |
| ROG Strix Z890-F Gaming WiFi | 430 | 16x 110A | "Not sure the F is worth the additional $50" (creator's figure) |
| ROG Strix Z890-E Gaming WiFi | 470 (US$40 more than the F) | 18x 110A | 7 M.2 (3 PCIe 5.0), 14 USB |
| ProArt Z890-Creator WiFi | Auto-captions render the price as "4 $90"; later the creator calls it "almost $500" | 16x 90A | 10GbE; two PCIe 5.0 x16 slots (x8/x8) |
| ROG Maximus Z890 Hero | 660 ("$170 more" than the Strix-E, "35% premium", creator's figures) | 22x 110A | 5GbE + 2.5GbE, 6 M.2 all PCIe 5.0 |
| ROG Maximus Z890 Apex | 715 | 22x 110A | 2 DIMM, overclocking board |
| ROG Maximus Z890 Extreme | 970 | 24 stages (amperage not restated) | Thunderbolt 5, 10GbE + 2.5GbE |
| ROG Strix Z890-I Gaming WiFi (ITX) | 450 | 10x 110A, fan-cooled VRM heatsink | Only 2 M.2; 2.5GbE |

### MSI

| Board | Price (US$) | Vcore VRM | Notes |
|---|---|---|---|
| Pro Z890-P WiFi | 240 | 14x 55A | Weaker stages than the Asus Prime Z890-P (14x 80A); 5GbE, Wi-Fi 7, 4 M.2 |
| Z890 Gaming Plus WiFi | 270 (US$30 more) | 14x 55A | Same as Pro-P plus heatsinks, Killer networking; "probably isn't going to be worth it" |
| MAG Z890 Tomahawk WiFi | 290 | 16x 90A | Wi-Fi 7, 5GbE, 4 M.2, 2x Thunderbolt 4, 10 rear USB all 5 Gbps or better |
| Pro Z890-A WiFi | Same as the Tomahawk (captions render "29 $"; the next sentence says "from $290") | 16x 90A | Same feature set as the Tomahawk |
| MPG Z890 Edge Ti WiFi | 370 (US$80 more) | 16x 90A | White; 5 M.2 |
| MPG Z890 Carbon WiFi | 500 (US$210 more than the Tomahawk) | Auto-captions run the figure together ("2110 amp"); stage count unclear | 13 rear USB all 10 Gbps+, 2.5GbE + 5GbE |
| MEG Z890 Ace | 650 (US$150 more than the Carbon) | 24x 110A | 10GbE. Creator: a 10GbE PCIe card costs from US$60, a good one US$100, so Carbon + card is the better deal |
| MEG Z890 Unify-X | 700 | 20 stages (vs Asus Apex 22x 110A) | 2 DIMM, OC board; PS/2 ports |
| MPG Z890I Edge Ti WiFi (ITX) | 370 | 10x 110A | 4 M.2, 5GbE, 2x Thunderbolt |

### Gigabyte

| Board | Price (US$) | Vcore VRM | Notes |
|---|---|---|---|
| Z890 UD WiFi 6E | 210 | 12x 60A | Wi-Fi 6E, 2.5GbE, 3 M.2, no pre-installed I/O shield, 4 USB 2.0 |
| Z890M Aorus Elite WiFi 7 (mATX) | 240 | 12x 60A | Tool-free M.2 heatsinks; "considerably better" than the Asus Prime Z890M-Plus |
| Z890 Eagle WiFi 7 | 240 | 14x 60A | Heatsinks on all 4 M.2; one USB4 port |
| Z890 Gaming X WiFi | 260 (US$20 more) | 16x 60A | Otherwise near-identical to the Eagle |
| Z890 Aorus Elite WiFi 7 | Auto-captions garble the price ("for2 $80"); stated as US$20 more than the Gaming X | 16x 80A | Rear I/O "a big downgrade" vs the Tomahawk |
| Z890 Aorus Elite X ICE | 330 (US$50 more) | 16x 80A | All white/silver; one Thunderbolt 4 |
| Gigabyte creator board (auto-captions render the name as "Rog") | 350 | 16x 80A | Only 2.5GbE; 9 rear USB |
| Z890 Aorus Pro ICE | 400 (US$70 more than the Elite X ICE) | Captions say "168 a"; creator says same VRM as the Elite X ICE | 5GbE, Intel Wi-Fi 7, extra Thunderbolt 4 |
| Z890 Aorus Master | 560 | 18x 110A | 10GbE; 14 rear USB |
| Z890 AI Top | 1,000 | 16x 80A | 30.5 x 28.5 cm (E-ATX); dual 10GbE, dual Thunderbolt 5 |
| Z890 Aorus Master AI Top | 1,300 (US$300 more than the AI Top) | 20x 110A | Drops Thunderbolt 5 for Thunderbolt 4 |
| Z890 Aorus Extreme AI Top | 1,900 | 22x 110A | Dual Thunderbolt 5, dual 10GbE, actively cooled memory |
| Z890I Aorus Ultra (ITX) | 350 (US$20 less than the MSI ITX) | Auto-captions garble the figure ("815 amp"); creator calls it the weakest power delivery, still "sufficient" for a 285K | 2 M.2, 2.5GbE, 6 rear USB |

### ASRock

| Board | Price (US$) | Vcore VRM | Notes |
|---|---|---|---|
| **Z890 Pro-A** | **190** (cheapest Z890; US$20 less than the Gigabyte UD) | 16x 60A | No Wi-Fi; 2.5GbE, 4 M.2, one Thunderbolt 4 |
| Z890 Pro RS | 220 | 16x 60A | Pre-installed I/O shield, bigger VRM heatsinks |
| **Z890 Pro RS WiFi** (black or white) | **230** | 16x 60A | Wi-Fi 6E, 2x Thunderbolt 4 |
| Z890 Live Mixer WiFi | 240 | 18x 80A | "Most powerful VRM at this price"; 14 rear USB, none USB 2.0 |
| Z890M Riptide WiFi (mATX) | 260 | 16x 80A | Only one PCIe slot; Wi-Fi 6E |
| Z890 Lightning WiFi | 270 | 18x 80A | Black twin of the Steel Legend |
| Z890 Steel Legend WiFi | 290 (US$50 premium over the Live Mixer) | 18x 80A | White twin of the Lightning |
| Z890 Riptide WiFi | 300 | 18x 80A | "Strong competitor" to the Tomahawk |
| Z890 Nova WiFi | 350 | Auto-captions run the figure together ("2110 amp"); stage count unclear | 6 M.2, 2.5GbE + 5GbE |
| Z890 Taichi Lite | 400 (US$50 more than the Nova) | 20x 110A | "Essentially the same board" as the Nova, worse heatsinks |
| Z890 Taichi | 500 ("a little over 40% more" than the Nova) | Same as the Taichi Lite | Extra RGB and tool-free parts |
| Z890 Taichi OCF | 600 | 22x 110A | 2 DIMM, OC board |
| Z890 Taichi Aqua | 1,000 | 28x 110A | Water blocks on VRM and M.2; 10GbE + 5GbE; no USB-A on rear I/O |
| Z890I Nova WiFi (ITX) | 300 (US$70 less than the MSI ITX) | 12x 110A | 3 M.2, 5GbE, 2x Thunderbolt 4 |

### Other brands

| Board | Price | Vcore VRM | Notes |
|---|---|---|---|
| Colorful iGame Z890 Flow V20 (captions say "AME") | Not known to the creator | 20x 90A | USB4 x4, no Thunderbolt |
| Maxsun iCraft Z890 Arctic | Not known to the creator | 16x 50A | Four x16 slots with lane splitting; 2x USB4 |

## Results (285K, Cinebench 2024, 1 h, 21°C)

| Metric | Value |
|---|---|
| Boards over 100°C or throttling | None; "no VRM thermal concerns" |
| Per-board peak VRM °C | Charts only, not narrated (the creator's "52° vs 70°" is a hypothetical example, not a result) |
| P-core average frequency spread, lowest to highest | Within 3% |
| EPS 12V power, most boards | 239-262 W (up to 23 W, "as much as a 10% fluctuation") |
| EPS 12V power, Gigabyte Z890 Eagle WiFi 7 | 268 W |
| EPS 12V power, MSI MPG Z890I Edge Ti WiFi | 289 W; creator links it to its "higher than expected" VRM temperature; BIOS version garbled by the captions ("7e 33v 1 A1") |
| Asus boards (red on chart) | EPS reading lower because some stages are fed from the 24-pin |
| Cinebench score spread | 6%; 5% excluding the Gigabyte Z890 UD (small outlier) |
| Boot time to Windows desktop (3-run average, after memory training) | 18-21 s |
| Memory: Gear 2 DDR5-8200 and 8400, 1 h stress | All boards pass |
| Memory: DDR5-8800 | 15 boards pass; 19 fail to POST; the rest crash or fail the stress test |

## Creator's picks (January 2025 prices)

| Segment | Pick | Price (US$) |
|---|---|---|
| Best value | **ASRock Z890 Pro-A** (if no Wi-Fi needed) | 190 |
| Next best value | ASRock Z890 Pro RS WiFi (2x Thunderbolt 4) | 230 |
| Also compelling (budget) | Gigabyte Z890 UD WiFi 6E; Gigabyte Z890 Eagle WiFi 7 | 210; 240 |
| Budget, not most competitive | MSI Pro Z890-P WiFi (likes the 5GbE) | 240 |
| Mid-range (~US$300) | **MSI MAG Z890 Tomahawk WiFi**; Gigabyte Aorus Elite WiFi 7 "decent"; Asus TUF inferior (one Thunderbolt 4, 2.5GbE) | 290 |
| mATX | Gigabyte Z890M Aorus Elite WiFi 7 | 240 |
| ITX | MSI MPG Z890I Edge Ti WiFi; ASRock Z890I Nova WiFi close second | 370; 300 |
| Extreme | Gigabyte Z890 AI Top (favourite) | 1,000 |

- No board is singled out as one to avoid on thermals; the criticisms are on value: Asus Prime Z890M-Plus and Prime Z890-P (price vs I/O), Asus Strix Z890-I (US$450, 2 M.2), MSI Gaming Plus (US$30 for heatsinks), ASRock Taichi Lite and Taichi (same board as the cheaper Nova), MEG Ace vs Carbon + 10GbE card, Gigabyte Aorus Master AI Top (US$300 more, loses Thunderbolt 5).
- The creator wishes Core Ultra CPUs were "a lot more impressive" and announces B850 roundups (videos 14 and 27).

## Relevance to the build

- **No change to the AM5 pick.** The cheapest viable Z890 is US$190 (no Wi-Fi) and US$230 with Wi-Fi, against US$130 for the creator's best-value B850 (ASRock B850M Pro RS, video 27, November 2025). Prices are ten months apart, so the gap is indicative only.
- Intel adds the board premium on top of a socket with no announced upgrade path (video 19).
- **Thermals:** every Z890 board stays safe with a 285K drawing about 240-290 W at 21°C, because even the cheapest boards ship 12-16 stages. At 40°C ambient the margin shrinks by about 19°C (inference), but no per-board temperatures were narrated, so no Z890 board can be ruled in or out for hot climates from this video.
- **Brazil:** no Brazilian prices here; any Intel comparison would need local quotes (general knowledge: Z890 boards are rarer than B850 locally, not checked).
- Unlike B850 (video 27), no Z890 board ships with a hard power limit or discrete MOSFETs in this test.
