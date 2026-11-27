# SSD

The SSD picks.
Prices are the 2026-11-23 ones in `data/prices.tsv` (sheet 15) unless a line says otherwise.

## Decision

| Role | Pick (R$) | Why |
|---|---|---|
| Builds A, B, C | Lexar NM790 1TB, LNM790X001T-RNNNG (1,349.99) | "Performance" tier of sheet 01 at almost half the WD SN850X; the ADATA Legend 900 1TB costs R$ 1,339.99 and is in the same tier, so buy the cheaper on the day |
| Build D | Lexar NM790 512GB (799.99) | Cost cut; a second drive can be added later |

- **What the evidence cannot do:** sheet 01 is one affiliate author's colour-coded tiers with no measurements, and its performance row lists the NM790 in 2TB only. No note measures the NM790 itself; load times by interface and SSD throttling are measured on other drives (videos 307, 309).
- **Timing:** NAND fell about 20% in recent weeks (video 195, November 2026).

- Sheet 01 (an SSD spreadsheet for the Brazilian market, updated 2026-11-15) is the only storage source so far. It rates drives by row colour, without published numbers, and its store links pay the author a commission.
- **Pick:** a 1TB-2TB PCIe 4.0 TLC drive from the "performance" tier.
  With DRAM: WD SN850X, Kingston KC3000 / Fury Renegade, Samsung 990 Pro. HMB but still "performance": Lexar NM790, HikSemi Future / Future Lite, Redragon Blaze, Teamgroup MP44 (not MP44L), WD SN7100 (sheet 01).
- **Avoid for the system drive:** the "bulk storage / secondary" tier, mostly QLC (Netac NV7000-Q, Crucial P3 / P3 Plus, Samsung 870 QVO, Kingston NV2 2TB-4TB), and the Kingston NV3 and Teamgroup MP44L, whose parts vary by batch (sheet 01).
- **PCIe 5.0:** the sheet's best Gen5 drive is the Samsung 9100 Pro (sheet 01). Gen5 adds little to game loading: against PCIe 3.0 it saves under 1 s in Starfield, 10% in Black Myth: Wukong, 15% (about 5 s) in Kingdom Come: Deliverance 2 and nothing in five other games, on a 9800X3D with an RTX 5090, while the cheapest 2TB Gen5 drives cost at least 40% more than Gen4 (video 307). That a Gen5 drive wants a heatsink in a 40°C room is general knowledge.
- **DRAM for the OS drive: sources disagree.** Linus Tech Tips "strongly" recommends a DRAM drive as the operating-system drive, for responsiveness during updates and scans as the drive fills, and calls HMB drives "perfectly performant" for games and secondary storage (video 308); video 307 measured no DRAM effect on game loads and only an 8-11% faster Steam file check. Video 307 measures and video 308 gives no numbers, so the pick stays on the HMB NM790. A DRAM drive in the same tier, the Kingston KC3000 1TB at R$ 2,035.06 (sheet 02), costs about R$ 685 more. Video 308 also lists the WD SN7100 and SN770 as DRAM-less and the SN850X with DRAM.
- **SATA, DRAM and cache (video 307, August 2025):** SATA SSDs load 36% slower than PCIe in Black Myth: Wukong, 46% in Kingdom Come: Deliverance 2, at least 60% in The Last of Us Part II and up to nearly 5x in Ratchet & Clank. No game load shows a DRAM effect; a Steam file check ran 8-11% faster on the three DRAM drives, which the creator says may be coincidence. By that test the HMB-based NM790 gives up nothing in games (inference, the NM790 is not in the test). SLC cache size decides long copies: a 123GB copy took 38% longer on the drive with about 48GB of cache than on the one with about 200GB.
- **SSD heat (video 309, August 2025):** an unnamed 1TB drive under 15 minutes of random writes with no airflow reaches 90-95°C bare and throttles at 85°C, from about 4,500 to about 1,200 MB/s. Under the motherboard's M.2 cover it peaks at 80-86°C and keeps its speed; with a Thermalright HR-10 Pro and its fan it stays at 40-44°C (US$25.90). The room temperature is not stated. In a 40°C room the cover's 86°C peak would cross the throttle point under sustained writes (inference); gaming is short reads, and the creator's own system drive sits at 44°C idle and 58°C loading programs. Use the board's M.2 cover where it has one.
- Prices: the sheet's Amazon BR prices are from July 2024, before the memory shortage (video 05), so they only show the ladder between models.
- **Brazil, 2026-11-19 (sheet 02), 1TB "performance" tier:** Lexar NM790 R$ 1,299.99 (LNM790X001T-RNNNG; the RNNNU SKU costs R$ 1,899.00), ADATA Legend 900 R$ 1,339.99, Samsung 990 Pro R$ 1,978.37, Kingston KC3000 R$ 2,035.06, Kingston Fury Renegade R$ 2,324.68, WD SN850X R$ 2,498.99, WD SN7100 R$ 2,591.75.
  2TB: KC3000 R$ 2,999.99, Legend 900 R$ 3,349.00, SN850X R$ 3,599.00; NM790 2TB has no store price.
  Pick the **NM790 1TB**: the cheapest "performance" drive, almost half the SN850X.
