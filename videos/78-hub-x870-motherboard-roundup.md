# 78 · X870/X870E roundup update (53 boards in total, new models tested)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** I Spent 9 Months Testing Every X870 Motherboard
- **URL:** https://www.youtube.com/watch?v=g7EBck-0F50
- **Date:** 2026-07-02
- **Transcript:** `sources/transcripts/20260702_i-spent-9-months-testing-every-x870-motherboard_g7EBck-0F50/`
- **Sponsor:** Ugreen (charging kit), not related to the boards.

This video is an update to HUB's earlier X870 roundup, recorded here as video 24 ([note](24-hub-x870-x870e-roundup-21-boards.md), October 2024).
It covers the models released since then; the charts show only the new boards.
The auto-captions write power stages as fused numbers ("1680 amp" = 16x 80A, "1480 amp" = 14x 80A, "1880 amp" = 18x 80A).
Where the fused number is ambiguous, the table says so instead of guessing.

## Test setup

- 53 X870/X870E models tested over 9 months in total; every rear USB port tested with a portable USB4 SSD.
- VRM: Ryzen 9 9950X, 1 h stress test, 21°C room, peak PCB temperature on the back of the board behind the VRM, K-type thermocouples.
- Performance: Cinebench 2026, 10-minute loop, Ryzen 9 9950X, board defaults ("optimized defaults", PBO not enabled).
  The creator also says the chart reflects behaviour "after an hour of load"; the captions give both durations.
- Power: measured on the EPS 12V rails during the same Cinebench loop.
- Steve: anything under 70°C is "effectively asleep" for a modern VRM; VRM components are typically rated for 105°C or higher.
- Context: the work started before the DRAM pricing crisis; people are buying few motherboards now.

## Boards covered (features and prices, US$, July 2026)

| Board | Chipset | Price (US$) | Vcore VRM | Notes |
|---|---|---|---|---|
| ASRock X870 Pro RS WiFi | X870 | 180 (180-185) | 14x 80A | Reference point for the Live Mixer; 2.5G LAN, 19 USB ports, ALC1220, 3 M.2 (Gen 5 + Gen 4 + Gen 3), 4 SATA |
| **ASRock X870 Live Mixer WiFi** | X870 | **190** (Steve thinks MSRP is about 230, 190 may be a sale) | 16x 80A | 5G LAN, 23 USB ports total, 16 on the rear IO (six USB 2.0, eight 5 Gbps, two USB4, none at 10 Gbps), 4 M.2 (two Gen 5, two Gen 4) all with heatsinks, ALC4082, extra PCIe x16 slot, 2 SATA |
| ASRock X870 Challenger WiFi | X870 | 200 (price not settled) | 16x 80A | 1 Gen 5 M.2 of 4, 2.5G LAN, ALC897, 9 rear USB (four USB 2.0, one 5 Gbps, two 10 Gbps, two USB4). "Doesn't make any sense" at this price |
| ASRock X870E Challenger WiFi | X870E | Not on sale; ASRock says under 250 | 16x 80A | Cheapest ASRock X870E; 6-layer PCB (Nova: 8), 2.5G LAN, Wi-Fi 7, ALC897, 4 M.2 (one shares lanes with USB4), screws on most M.2 heatsinks, 12 rear USB (two USB 2.0, three 5 Gbps, five 10 Gbps, two USB4), black or white |
| ASRock X870E Nova WiFi | X870E | 250 | — | Previous cheapest ASRock X870E |
| **ASRock X870 Nova WiFi** | X870 | 240 | 18x 80A | Debug LED, power/reset buttons, extra M.2, PCIe quick release; one Gen 5 M.2, no third x16 slot, 10 rear USB (four USB 2.0, three 5 Gbps, two 10 Gbps, two USB4); 5G LAN, Wi-Fi 7, ALC4082. Not worth +50 over the Live Mixer |
| **ASRock X870 Taichi Creator** | X870 | 320 | 18x 80A | 10G LAN, dual PCIe 5.0 x8/x8, 4 M.2, DAC. **USB design flaw, avoid** (see below) |
| ASRock X870E Taichi OCF | X870E | 500 | 22x 110A | OC board, 2 DIMMs, 6 M.2, dual PCIe 5.0 x16 (x8/x8), 5G LAN, Wi-Fi 7, ALC4082, dual BIOS switch, PS/2 |
| MSI MAG X870E Gaming Plus Max WiFi | X870E | 240 (+20 over the non-Max) | 14x 60A | 64 MB BIOS, white/silver, PCIe and antenna quick release; rear IO: one USB4, one 20 Gbps, three 10 Gbps, four USB 2.0 |
| MSI MAG X870 Tomahawk WiFi | X870 | 220 | 14x 80A | From the earlier roundup |
| MSI MAG X870E Tomahawk WiFi | X870E | 320 | 14x 80A | +100 over the X870 version for a second chipset (4 more PCIe 4.0 lanes); same IO and layout. "Very small upgrade" |
| MSI MAG X870E Tomahawk Max WiFi | X870E | about 330 (should cost 10 more) | 14x 80A | Same with 64 MB BIOS; makes more sense than the non-Max |
| MSI MAG X870E Tomahawk Max WiFi PZ | X870E | 320 | 14x 80A | Rear-connector (Project Zero) board, needs a compatible case |
| MSI MPG X870E Carbon WiFi | X870E | 390 (started at 500; 360 in the conclusion) | 18x 110A | 13 rear USB, slowest 10 Gbps. Recommended at the discount |
| MSI MPG X870E Carbon Max WiFi | X870E | 500 | 18x 110A | Only change: 64 MB BIOS. Almost 30% premium (+110), "would not buy" |
| MSI MEG X870E Ace Max | X870E | 700 | 18x 110A | 10G LAN, ALC4082, 5 M.2, all three PCIe slots on the CPU (x16 or x8/x8), front 20 Gbps port at 60 W (Carbon: 27 W) |
| MSI MEG X870E Godlike | X870E | 900 | 24x 110A | EATX, 15 rear USB all 10 Gbps or faster, 7 M.2 (5 + 2 on an expander that drops the main slot to x8), 4-inch LCD, 10-layer PCB |
| MSI MEG X870E Godlike X Edition | X870E | 1,300 | 24x 110A | 1,000 units; same hardware as the Godlike plus collectibles |
| MSI MEG X870E Unify-X Max | X870E | Not on sale | 18x 110A | OC board, 2 DIMMs, 4 PCIe slots (3rd PCIe 4.0 x4, 4th PCIe 3.0 x4), 5 M.2, 5G LAN, Wi-Fi 7, two USB4, PS/2, external tuning controller |
| MSI MPG X870I Edge Ti EVO WiFi (ITX) | X870 | 400 | 8x 110A, active cooling | 3 M.2 via a 5-in-1 expander, two USB4, 5G LAN, Wi-Fi 7, 8 rear USB (six 10 Gbps + two USB4). Best X870 ITX |
| Asus ROG Strix X870-I Gaming WiFi (ITX) | X870 | 400 | — | 2 M.2 |
| Gigabyte X870I Aorus Pro ICE (ITX) | X870 | about 300 | — | 2 M.2 |
| Gigabyte X870 Eagle | X870 | 170 | — | Gigabyte's cheapest X870 |
| Gigabyte X870 Aorus Stealth ICE | X870 | 300 | 16x 80A | Rear-connector white board, 64 MB BIOS, decorative backplate with no thermal pads; 5G LAN, two USB4, three 10 Gbps, four 5 Gbps, four USB 2.0 |
| Gigabyte X870 Aorus Elite WiFi 7 | X870 | 275 (230 in the conclusion) | — | Recommended at 230 |
| Gigabyte X870E Aorus Elite (non-X3D) | X870E | 280 (conclusion) | — | Recommended |
| Gigabyte X870 Aorus Elite X3D | X870 | 310 | — | |
| Gigabyte X870E Aorus Elite X3D | X870E | 360 | 16x 80A | |
| Gigabyte X870E Aorus Elite X3D ICE | X870E | 370 (white costs about 10 more than black) | 16x 80A | 64 MB BIOS, 5G LAN, Qualcomm Wi-Fi 7, 2nd M.2 shares with USB4, rear: six 10 Gbps, three 5 Gbps, two USB4, no USB 2.0. "X3D Turbo Mode 2.0" is "something you almost certainly don't want to use" |
| Gigabyte X870E Aorus Pro X3D (ICE) | X870E | Under 20% over the Elite X3D (no figure) | 18x 110A | 8-layer PCB (Elite: 6). Not worth it over the Elite |
| Gigabyte X870E Aorus Master X3D (ICE) | X870E | Nearly 40% over the Pro X3D (no figure) | 18x 110A | DAC, extra 10G LAN, finned heatsink; rear: eight 10 Gbps, one 20 Gbps, two USB4 |
| Gigabyte X870E Aero X3D Wood | X870E | 485 | 16x 60A | Weakest VRM of the new premium boards; 8-layer PCB, dual 5G LAN, 11 rear USB (one 20 Gbps, two USB4) |
| Gigabyte X870E Aorus Extreme X3D AI Top | X870E | 1,000 | 24x 110A | 305 x 285 mm, side-angled connectors, active M.2 and DDR fan add-ons, LCD, backplate with thermal pads, dual 10G LAN, 12 rear USB all 10 Gbps or faster |
| Colorful iGame X870E Vulcan OC | X870E | Not on sale | 18x 110A | 2 DIMMs, 5 M.2, two x16 slots, 5G LAN, Wi-Fi 7, 12 rear USB (two USB 2.0, four 5 Gbps, four 10 Gbps, two USB4); BIOS "not nearly as well polished" |
| Sapphire Nitro+ X870EA Phantom Link Polar Edition | X870E | 420 (MSRP) | "1690 a" in captions, probably 16x 90A (not confirmed) | Power slot for the matching Nitro+ RX 9070 XT Phantom Link (about 1,000); 8-layer PCB, 4 M.2 (two Gen 5), 12 rear USB, 5G LAN, Wi-Fi 7, BT 5.4 |
| Sapphire Pure X870A WiFi 7 | X870 | 250 (MSRP) | 16x 55A | 3 M.2 (one Gen 5), screws on all M.2 heatsinks, 5G LAN, ALC897, **one** USB4 port, 7 Type-A (one 10 Gbps, four 5 Gbps, two USB 2.0), no optical out |
| Asus TUF Gaming X870E-Plus WiFi 7 | X870E | 310 | 16x 80A | 8-layer PCB, 4 M.2 (2nd Gen 5 halves the GPU slot to x8), no debug LED/buttons, screwed M.2 heatsinks, 13 rear USB, 2.5G LAN, ALC1220P. "Asus tax" |
| Asus TUF Gaming X870-Pro WiFi 7 W Neo | X870 | 360 (two US retailers; about 7% more than the X870E-Plus in Australia) | 16x 80A | White, NitroPath DRAM, full Q-design toolless, 2nd Gen 5 M.2 at x2 by default or x4 with both USB4 disabled; 10 rear USB, 5G LAN |
| Asus ROG Strix X870E-E Gaming WiFi 7 Neo | X870E | 470 | Captions say "1698", likely 16x 90A (not confirmed) | 8-layer PCB, NitroPath, loading the 2nd Gen 5 M.2 does not cut the GPU slot, toolless, 5G LAN, ALC4080 |
| Asus ROG Crosshair X870E Apex | X870E | 730 | 18x 110A | OC board, 2 DIMMs, 5 M.2 (2 on DIMM.2 card), GPU slot drops to x8 or x4 with M.2 populated, PS/2, 5G LAN |
| Asus ROG Crosshair X870E Dark Hero | X870E | 700 | 20x 110A | Dual 5G + 10G LAN, 5 M.2, 10 rear USB (five Type-C), full toolless |
| Asus ROG Crosshair X870E Hero BTF | X870E | 760 | 18x 110A | Rear connectors, GPU power slot up to 600 W (needs BTF GPU and case), front Type-C 27 W (Hero: 60 W), 5G + 2.5G LAN, no 10G |
| Asus ROG Crosshair X870E Extreme | X870E | 1,000 | 20x 110A | EATX, 5-inch LCD, 5 M.2 (3 Gen 5 on board, 2 Gen 4 on card), 12 rear USB, dual 5G + 10G LAN |

## ASRock X870 Taichi Creator USB flaw

| Item | Value |
|---|---|
| Affected ports | Four USB 3.2 Gen 1 (5 Gbps) labelled "Ultra USB Power" |
| Trigger | Any device drawing more than 4.5 W |
| Effect | Over-current protection disables all four ports until a full restart |
| Other boards with the same test device | About 50 Z890, over 50 B850, over 50 X870/X870E; none failed |
| Ports that do handle external SSDs | 8 |
| ASRock response | Footnote on the spec page; calls it a "design choice" |
| Verdict | Needs a hardware revision; avoid at US$320 |

## VRM results (9950X, 1 h, 21°C ambient, new boards only)

| Board | Price (US$) | Peak VRM |
|---|---|---|
| Gigabyte X870E Aorus Extreme X3D AI Top | 1,000 | **48°C** |
| ASRock X870E Taichi OCF | 500 | 51°C |
| ASRock X870 Nova WiFi | 240 | 52°C |
| Gigabyte X870E Aorus Elite X3D ICE | 370 | 53°C |
| Gigabyte X870E Aorus Pro X3D ICE | — | 53°C |
| Gigabyte X870E Aorus Master X3D ICE | — | 54°C |
| Asus ROG Crosshair X870E Extreme | 1,000 | 55°C |
| **MSI MAG X870E Gaming Plus Max WiFi** | 240 | **55°C** |
| ASRock X870E Challenger WiFi | under 250 | 58°C |
| Gigabyte X870 Aorus Stealth ICE | 300 | 58°C |
| MSI X870E Godlike X Edition | 1,300 | 59°C |
| **ASRock X870 Live Mixer WiFi** | **190** | **59°C** |
| MSI X870E Godlike | 900 | 60°C |
| MSI MAG X870E Tomahawk WiFi | 320 | 60°C |
| ASRock X870 Taichi Creator | 320 | 60°C |
| Asus ROG Strix X870E-E Gaming WiFi 7 Neo | 470 | 60°C |
| Asus ROG Crosshair X870E Dark Hero | 700 | 60°C |
| Asus ROG Crosshair X870E Hero BTF | 760 | 60°C |
| Sapphire Nitro+ X870EA Phantom Link Polar | 420 | 61°C |
| MSI MEG X870E Unify-X Max | — | 61°C |
| Asus TUF Gaming X870-Pro WiFi 7 W Neo | 360 | 62°C |
| ASRock X870 Challenger WiFi | 200 | 62°C |
| MSI MEG X870E Ace Max | 700 | 62°C |
| MSI MPG X870I Edge Ti EVO WiFi (ITX) | 400 | **86°C** (pass) |

- Most new boards: 58-62°C. Every ATX board passed "with flying colors".
- ITX boards run 20-30°C hotter than ATX with the same 200 W+ load; 86°C is within limits.
- The Live Mixer at US$190 beats boards that cost five times as much.
- The video names no failures among the new boards; boards not read out on the chart (Sapphire Pure, Asus TUF X870E-Plus, Aero X3D Wood, Colorful Vulcan, MSI Carbon Max) have no VRM figure in the captions.

## Cinebench 2026 (10-minute loop, 9950X, board defaults)

| Board | Score |
|---|---|
| Gigabyte X870E Aero X3D Wood | **2,415** |
| Colorful iGame X870E Vulcan OC | 2,400 |
| ASRock X870 Challenger WiFi | 2,390 |
| Asus ROG Crosshair X870E Dark Hero | about 2,390 ("same kind of performance") |
| Asus ROG Crosshair X870E Extreme | "mid 2,300s" |
| ASRock X870E Challenger WiFi, ASRock X870 Nova WiFi, Asus Hero BTF | Bottom of the chart (no figure read out) |

- Spread between the highest and lowest new board: about 5%.
- Cause: default PPT/TDC/EDC limits, not VRM hardware. With PBO enabled, the bottom boards "immediately jump" to about 2,400.

## Power, EPS 12V (same loop)

| Board | Power (W) |
|---|---|
| ASRock X870E Challenger WiFi | **213** (most conservative, sticks to AMD limits) |
| ASRock X870 Nova WiFi | 214 |
| ASRock X870E Taichi OCF | 218 |
| ASRock X870 Taichi Creator | 219 |
| Asus ROG Crosshair X870E Extreme | 219 (with a mid-2,300s score: efficient VRM, per Steve) |
| Asus ROG Crosshair X870E Hero BTF | 220 |
| MSI MAG X870E Gaming Plus Max WiFi | 223 |
| Mainstream range (Strix X870E-E Neo, Live Mixer, Dark Hero, Aorus Extreme X3D AI Top, Godlike, Godlike X) | 223-231 |
| Bottom of the chart (boards not named) | Higher; deviation mostly within 10%, up to 20% at the extremes |

## ASRock AM5 CPU failures

| Item | Detail |
|---|---|
| Affected | ASRock 600 and 800 series boards with Ryzen 9000, mainly 9800X3D and 9950X, not limited to them |
| Reports | Over 100 failures |
| ASRock's first answer | User error (socket debris, memory incompatibility) |
| Root cause acknowledged | Default PBO limits, TDC and EDC set too high |
| Fix | BIOS revision "3.2. 25" in the captions (exact version unclear) lowers the limits |
| Remedy | Free motherboard replacement; dead CPUs go through AMD or the retailer |
| Status | Failures still reported on newer BIOS, possibly damage already done |
| Steve's own result | Could not reproduce in months of trying; friends with ASRock X3D builds report no issue |

Steve: "the ASRock brand ... tainted by those reliability issues".
ASRock's new boards in this test draw the least power at defaults, "probably in an effort to avoid CPUs burning up in the socket".

## 64 MB BIOS

- 32 MB boards will still support future AM5 CPUs such as Zen 6.
- As more CPUs arrive, the AGESA grows and 32 MB boards will need cut-down BIOS interfaces, as happened on AM4.
- 64 MB boards avoid that. Worth about US$10-20, not US$110 (Carbon Max).

## Creator's conclusions

- Every X870/X870E VRM is "extreme overkill" and handles a 200 W Ryzen 9 9950X3D2. Choose on regional price, features, connectivity and PCIe lane management, not on power delivery.
- Under US$200: **ASRock X870 Live Mixer WiFi (US$190)**: 16x 80A, 59°C, 5G LAN, ALC4082, 4 M.2 with heatsinks. The price may be a sale (MSRP about 230). Weigh the ASRock CPU-failure reports.
- US$200-250: **MSI MAG X870E Gaming Plus Max WiFi (US$240)**: dual chipset, 64 MB BIOS, 55°C, 223 W, "most cost-effective way to get the full X870E experience".
- **MSI MPG X870E Carbon WiFi** (original) at US$360-390: buy it, not the Carbon Max at US$500.
- Gigabyte X870 Aorus Elite WiFi 7 (US$230) and X870E version (US$280): excellent. Aorus ICE and Stealth ICE: excellent. Aero X3D Wood: not for him. Rest of the X3D range: impressive.
- Unlimited budget: Asus Crosshair X870E Dark Hero (best standard ATX), MSI Godlike / Godlike X, Gigabyte Aorus Extreme X3D AI Top.
- ITX: MSI X870I Edge Ti EVO WiFi is best (3 M.2), but runs much hotter than the Asus ITX.
- Avoid: ASRock X870 Taichi Creator (USB flaw). Poor value: X870 Challenger at US$200, MSI X870E Tomahawk non-Max (+100 for a second chipset), Carbon Max, Asus TUF X870E-Plus (Asus tax), Sapphire Nitro+ Phantom Link without the matching GPU, OC boards (Apex, Unify-X, Taichi OCF) for gaming.

## Relevance to the build

- **No gaming FPS in this video.** At 1080p and 1440p the board does not change frame rates; HUB's B850 roundup reached the same conclusion for Ryzen 5/7 (video 14).
- **Heat:** the tests run at 21°C. Inference: VRM temperature tends to rise roughly with ambient, so at 40°C add about 19°C.
  ATX boards at 48-62°C would land at about 67-81°C, still under the 105°C rating, and with a Ryzen 5/7 (much less than 200 W) far lower.
  The ITX board at 86°C could approach 105°C at 40°C ambient under a Ryzen 9: avoid ITX for a hot room unless the CPU is a Ryzen 5/7.
- **X870 vs B850:** the cheapest good X870 here (Live Mixer, US$190, 16x 80A, 59°C) costs about US$50 more than the best-value B850, ASRock B850 Pro-A (US$140, 14x 80A, video 14).
  What X870 adds is USB4 (two ports, "mandatory" per Steve), Wi-Fi 7, more M.2 and USB. None of it raises gaming FPS.
  The 64 MB BIOS is the only feature here that ages better; it does not decide CPU support.
  For a gaming build at 1080p/1440p, B850 remains the value pick; X870 only if those features are wanted at a small premium.
- **ASRock CPU failures:** video 14's top B850 value picks are ASRock boards. This video reports over 100 failures on ASRock 600/800 series boards with Ryzen 9000 (9800X3D and 9950X most cited), caused by ASRock's default TDC/EDC, with failures still reported after the BIOS fix.
  The analysis should weigh this against ASRock's thermal lead, and with an ASRock board the latest BIOS should be flashed before the CPU runs loads.
- **Brazil:** all prices are US retail, July 2026, during a DRAM pricing crisis; they were not checked against the Brazilian market. The Live Mixer's US$190 may be a temporary sale.
