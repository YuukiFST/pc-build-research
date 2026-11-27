# Motherboard

The motherboard picks.
Prices are the 2026-11-23 ones in `data/prices.tsv` (sheet 15) unless a line says otherwise.

## Decision

| Role | Pick (R$) | Why |
|---|---|---|
| Builds B, C, D, E (AM5) | Gigabyte B850M Gaming X WiFi6E, mATX (1,378.89) | 10x 60A with no power limit (video 14), "next best mATX" (video 27). A Ryzen 5 or a 7800X3D runs at full speed on the cheapest AM5 board (videos 170, 192), so the R$ 408.90 over the ASRock B850M Pro-A buys distance from the ASRock failures (videos 27, 78, 286), not VRM. Builds B and E moved to it on 2026-11-27, the user's decision |
| Build A, AM4 | MSI B550M Pro-VDH WiFi (848.90) | Best-value B550 in 2020 tests: 71°C with a 140 W Ryzen 9 in a 21°C room (video 25), about 90°C at 40°C under that load (inference); the 5500X3D draws less |

- **Rejected, ASRock B850M Pro-A (969.99):** ASRock AM5 boards carry the CPU-death reports, so none enters a build (the user's rule, 2026-11-27). 8x 50A, "the same board as the Pro RS without the larger heatsinks" (video 14); its own VRM temperature is unmeasured, and the Pro RS held a 9950X at 77°C in a 21°C room (video 14). It saves R$ 408.90, and no desktop Ryzen 7000 death is named in the reports (videos 286, 287). Against it, video 27 recommends ASRock AM5 boards only to buyers who will never fit an X3D, and Gamers Nexus advises against buying ASRock at all while the cause is unknown (video 286). The Gigabyte board also takes a Ryzen 5 9600X or an X3D later (video 78).
- **The measured ASRock costs more:** the B850M Pro RS is R$ 1,480.98 (sheet 15), above the Gigabyte.
- **A Ryzen 5 or an X3D needs no premium VRM:** all 22 X670E boards stayed under 80°C with a 7950X (video 170), and all 20 X870 boards passed (video 24).
- **AM4 in a hot room:** the MSI B550M Bazooka is the board the creator names for a warm environment (video 25); it has no price here. B550 boards are disappearing from Brazilian stores (video 272).

- **Brazil, 2026-11-19 (sheet 02):** the ATX B850 Pro-A and the B850M Riptide WiFi are not on meupc.net.
  Replacements: **ASRock B850M Pro-A** (R$ 899.99), "the same board as the Pro RS without the larger heatsinks", 8x 50A (video 14); B850M Pro RS R$ 1,418.86; B850M Steel Legend WiFi (R$ 1,748.90), the white Riptide with the same 12x 60A (video 14).
  A Ryzen 5 7600 draws 88 W (video 34), far below the 9950X load the Pro RS held at 77°C (video 14), so the smaller heatsinks should not matter even at 40°C (inference).
  Non-ASRock pick for a Ryzen 9000 or X3D: Gigabyte B850M Gaming X WiFi6E (R$ 1,378.89; 10x 60A, no power limit, video 14; "next best mATX", video 27). The ASRock B850M-X costs R$ 1,699.00, more than the Pro RS, and has a 160 W limit (video 27): skip it.
- AMD ended B650 production; B850 is the default going forward (video 14).
- ASRock B850 Pro RS: 54°C with a Ryzen 9 9950X. The B850 Pro-A (US$140) has the same 14x 80A VRM and placed at the top (video 14).
- ASRock B850M Pro RS: 77°C with no power limit (video 14). In November 2025 it costs US$130 and is the creator's "best value B850", running a 9950X with no power limit; the B850 Pro-A "can handle the 9950X with ease" (video 27).
- **40°C ambient:** tests run at 21°C. The creator says avoid boards over 90°C "especially in a warm climate" (video 10), so the picks stay among boards measured at about 80°C or less, or with a sibling that was.
- With a Ryzen 5 the VRM barely affects performance, but a board that sustains a Ryzen 9 keeps the upgrade path (videos 11 and 14).
- **ASRock and X3D chips:** video 27 recommends ASRock AM5 boards only to buyers who will never use an X3D, because it is unclear the failures are fixed and other CPUs are reportedly dying too.
  Desktop deaths are named only on Ryzen 9000, mostly the 9800X3D; Ryzen 7000 is named in the ASRock Rack B650D4U server-board failures, which were fixed with replacement boards, and in one instability report (video 286). Video 27 mentions other CPUs dying too and video 78 says the failures are "not limited to" the 9800X3D and 9950X. If the plan includes an X3D upgrade, it weighs against ASRock; update the BIOS before installing one either way.
- ASRock's entry B850 boards (captions garble the names) have a 160 W hard limit, irrelevant for a Ryzen 5 (video 27).
- ASRock B850 Challenger WiFi (ATX, two x16 slots): 70°C with no limit, expected US$180 (video 27).
- X870/X870E: all 20 boards passed at 50-76°C, but the cheapest costs US$200-220, not worth it for this build (video 24).
  HUB's July 2026 update agrees: every ATX X870 board ran its VRM at 48-62°C at 21°C (only the MSI X870I Edge Ti EVO ITX reached 86°C); picks are the ASRock X870 Live Mixer WiFi (US$190, probably a sale price, about US$230 normally), MSI MAG X870E Gaming Plus Max WiFi (US$240) and Gigabyte X870 Aorus Elite WiFi 7 (US$230). Avoid the ASRock X870 Taichi Creator, whose four "Ultra USB Power" ports shut off together above 4.5 W until a restart. The cheapest good X870 costs about US$50 more than the B850 Pro-A and adds USB4, Wi-Fi 7 and M.2 slots, no FPS (video 78).
- **ASRock CPU deaths, the investigations before video 78:** Gamers Nexus, September 2025 (video 286): failures reported on BIOS 3.15, 3.20, 3.25 and 3.30, with posts on 3.40; six BIOS updates in nine months. Of over 280 self-reported failures 81% are on ASRock, 13% on ASUS and about 2.5% each on Gigabyte and MSI; by chipset B850 103, X870 61, X870E 60, B650 37; the most reported board is the B850I Lightning WiFi, 32. Over 200 hours on a board that had killed a CPU reproduced nothing, and the BIOS 3.40 voltage option changed no behaviour. AMD blames "some ODM BIOS not following the values given by AMD". GN's advice: "If you don't have one and you're worried about it, then don't buy ASRock". The sample is a Reddit form, biased toward ASRock.
  JayzTwoCents, February 2026 (video 287): failures returned after the 9850X3D launch, almost 80% of the reports on ASRock, 108 incidents in one community data set, only the 9800X3D named. His advice: newest BIOS, no PBO, no added voltage, only a negative Curve Optimizer.
- **ASRock CPU deaths, update (video 78):** over 100 reported Ryzen 9000 failures on ASRock 600/800-series boards; ASRock traced them to its own default TDC/EDC settings and released a BIOS fix (the captions garble the version), but failures are still reported after it, and HUB could not reproduce the problem. This widens video 27's warning beyond X3D chips to Ryzen 9000 in general. A Ryzen 5 7500F/7600 is Ryzen 7000 and is not named in the reports; update the BIOS before first boot either way.

**Avoid:**
- Asus Prime B850M-K (128°C) and Prime B850 Plus WiFi (110°C) (video 14).
- Gigabyte B850 Gaming WiFi 6 (150 W limit, 85°C), Gigabyte B850M Eagle WiFi 6E (91°C) (video 14); both again on the avoid list (video 27).
- MSI Pro B850M-P WiFi (140 W limit, 121°C without it) (video 14); over 120°C without its limit (video 27).
- Asus B850 Max Gaming WiFi W (over 100°C) and Sapphire Pulse B850M (150 W hard limit) (video 27).
- B650: every Asus Prime B650, Gigabyte B650M Gaming WiFi, B650M K, B650M D3HP, B650M C V2, MSI Pro B650M-P/B, ASRock B650M-H/M.2+ (videos 11, 12 and 13).
