# 308 · Linus Tech Tips: Please stop buying the wrong SSD

- **Channel:** Linus Tech Tips
- **Title:** Please Stop Buying the Wrong SSD
- **URL:** https://www.youtube.com/watch?v=3uG1hGXh5xU
- **Date:** 2026-04-08 (9 min)
- **Transcript:** `sources/transcripts/20260408_please-stop-buying-the-wrong-ssd_3uG1hGXh5xU/`, read from YouTube's transcript panel with `scripts/yt_panel_transcript.py` on 2026-11-27, after the caption download returned `no-captions` and then HTTP 429.
- **Captions:** "cold hard cash" is a pun on cache; "minimize where" is wear; "WDL SA510" is the WD Blue SA510; "NetApp" may be a caption error for another brand (unconfirmed).
- **Sponsor:** Sihoo Doro C300 Pro V2 chair (not recorded; the captions give a US$50 mailing-list saving).
- Found on a trusted channel for the SSD question of DRAM against HMB. An explainer with no benchmarks: no speeds, temperatures or prices are spoken.

## How an SSD stores its map

| Method | What the creator says |
|---|---|
| DRAM cache on the drive | holds the flash translation layer (the map of where data sits on the NAND); speeds lookups, most as the drive fills, and helps pick blocks to erase and write to reduce wear; the best of the three |
| Host memory buffer (HMB) | uses a little system RAM over PCIe for the map; not as fast or as large as onboard DRAM, but the PCIe link gives "decent performance"; used on lower-cost NVMe drives |
| Map on the NAND | the fallback with neither |

## Which drives have DRAM (as spoken)

| Drive | DRAM |
|---|---|
| WD SN850X | yes |
| WD SN750 | yes |
| WD SN750 SE | no (and PCIe 4.0, which it "hardly takes advantage of") |
| WD SN770, SN7100 | no |
| WD Blue SA510 2TB (SATA) | yes |
| WD Blue SA510, smaller sizes | no |

- Brands that at times did not disclose DRAM: WD, SanDisk, Seagate, MSI, Corsair, Crucial and one more the captions give as "NetApp".
- Brands that list DRAM on the product page or data sheet: Samsung, Kingston, Acer Predator, and SanDisk's new Optimus line.
- He calls WD "dead as an SSD brand now", with SanDisk a separate company.

## Creator's conclusions

- DRAM-less does not make an SSD bad: a modern HMB drive can be "perfectly performant", especially as a secondary drive or for gaming, and real-world performance beats the spec sheet.
- He "strongly" recommends DRAM for the operating-system drive: responsiveness during background work such as updates and virus scans, more so as the drive ages and fills. DirectStorage games may also benefit.
- Buy from brands that disclose DRAM, and complain to those that hide it.

## Relevance to the build

- The builds use the HMB Lexar NM790 (sheet 01) as their only drive, so it is also the OS drive. This video recommends DRAM there; video 307 measured no DRAM effect on game loads, only an 8-11% faster Steam file check on the DRAM drives. Video 307 measures and this video states an opinion with no numbers, so the pick follows video 307; see [storage.md](../analysis/storage.md).
- The WD SN7100, in sheet 01's "performance" tier, has no DRAM by this video.
