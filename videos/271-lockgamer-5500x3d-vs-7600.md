# 271 · Lock Gamer Hardware: Ryzen 5 5500X3D against the Ryzen 5 7600

- **Channel:** Lock Gamer Hardware
- **Title:** TESTEI LADO A LADO o 5500X3D e o 7600 e FIQUEI EM CHOQUE!
- **URL:** https://www.youtube.com/watch?v=O5djERqHDxM
- **Date:** 2025-11-16 (17 min)
- **Transcript:** `sources/transcripts/20251116_testei-lado-a-lado-o-5500x3d-e-o-7600-e-fiquei-em_O5djERqHDxM/`
- **Captions:** auto-generated Portuguese (`pt-orig`), translated into English here.
- **Sponsor:** GVG Mall software keys (skipped, numbers kept below).
- **Related notes:** every game result for the two CPUs is identical to video 272 (August 2025), so this video re-uses that data rather than re-testing.
  The Blender and Cinebench figures are new here and match video 277.
  Other 5500X3D notes: 02, 19, 36, 69, 270.

## The CPUs (as the creator lists them)

| Item | Ryzen 5 5500X3D | Ryzen 5 7600 |
|---|---|---|
| Architecture / node | Zen 3, 7 nm | Zen 4, 5 nm |
| Cores / threads | 6 / 12 | 6 / 12 |
| Base / max boost | 3.0 / 4.0 GHz | 3.8 / 5.1 GHz |
| L3 cache | 96 MB | 32 MB |
| TDP | 105 W | 65 W |
| Box cooler | none | yes |
| PCIe | 4.0 (needs a B550 or X570 board) | 5.0 |
| Memory | DDR4 | DDR5 |

## Test setup

| Item | AM4 | AM5 |
|---|---|---|
| Board | X570 | X870E |
| Memory | 32 GB DDR4-3600 | 32 GB DDR5-6000 |

- Shared: Corsair H150i 360 mm AIO on both CPUs (the 7600's box cooler was not used), Corsair HX1500i PSU, Corsair MP600 4 TB SSD, RTX 5090.
- 1080p, mostly medium presets.
- Video 272 listed the AM5 bench as an X870 with 48 GB of DDR5-6000 and the AM4 bench as an X570S; the same FPS figures appear in both videos.
- Power figures are for the whole system.
- Ambient is not stated.

## Productivity

| Test | 5500X3D | 7600 | Notes |
|---|---|---|---|
| Blender (time, lower is better) | 3:58 | 2:56 | 5500X3D takes 35% longer |
| Blender, system power | 190 W | 215 W | |
| Cinebench R24 multi | 631 (see note) | 790 (see note) | The auto-captions give both scores to the 5500X3D; video 277 gives 631 to the 5500X3D |
| Cinebench R24 multi, system power | | | 10 W apart (no figures spoken) |
| Cinebench R24 single | 88 | 108 | |
| Cinebench R24 single, system power | 130 W | "a little more" (no figure spoken) | |

## Games, 1080p, RTX 5090 (average / 1% low FPS)

| Game (preset) | 5500X3D | 7600 | Gap spoken |
|---|---|---|---|
| Alan Wake 2 (low) | 140 / 95 | 121 / 91 | 5500X3D +16% / +4% |
| Call of Duty Black Ops 6 (multiplayer) | 227 / 167 | 204 / 152 | +11% / +10% |
| Counter-Strike 2 (medium) | 585 / 208 | 514 / 172 | +14% / +21% |
| Cyberpunk 2077 (medium) | 191 / 138 | 155 / 101 | +23% / +37% |
| Oblivion Remastered (medium) | 115 / 85 | 112 / 82 | 3% / 4%, within margin of error |
| Fortnite (medium) | 325 / 264 | **363 / 290** | 7600 ahead, "10-12%" |
| Horizon Forbidden West | 144 / 98 | 136 / 93 | +6% / +5% |
| Indiana Jones and the Great Circle (medium) | 246 / 194 | **257 / 209** | "very close" |
| Starfield (medium) | 102 / 82 | 84 / 69 | +21% / +19% |
| Star Wars Outlaws (medium) | 85 or 84 / 56 or 59 | 85 or 84 / 56 or 59 | technical tie; the creator speaks "85, 84" and "56, 59" without saying which is which (video 272 gives 85 / 56 to the 5500X3D, 84 / 59 to the 7600) |
| The Last of Us Part II (medium) | 126 / 98 | **138 / 107** | 7600 ahead |
| **Average** | **208 / 135** | 197 / 130 | 5500X3D +6% / +4% |

- Oblivion's 1% low for the 5500X3D is 85 here and 84 in video 272.

## Power and temperature in games

- System power: the two systems are "very close", about 30 W apart; which one draws more and the watts are not spoken.
- Temperature: "very close" on the same 360 mm AIO; no °C figure is spoken.

## Prices and costs spoken

| Item | Price |
|---|---|
| Air cooler the creator says to add for the 5500X3D (and recommends for the 7600) | about R$ 150-200 |
| Sponsor: Windows 11 Pro key (code LOCK, Black Friday) | R$ 136 |
| The two CPUs | "roughly the same price range" in Brazil, November 2025 (no figure) |

## Creator's conclusions

- Performance and price are very close; the difference is measurable but "not feelable".
- The 7600 can run on its box cooler; the 5500X3D needs a bought cooler, so add it to the cost.
- New build with the budget for it: go AM5, which keeps an upgrade path and moves to DDR5.
- Already on AM4: the 5500X3D is an excellent last upgrade at a reasonable price.
- With an RTX 5060 Ti or RX 9060 XT at 1080p the gap "practically disappears", except in CS2 at very low settings; an RTX 5060 already bottlenecks with a 5600 or i5-12400F in some cases.
- PCIe 4.0 vs 5.0 does not matter with current GPUs; B350 and B450 boards give the 5500X3D only PCIe 3.0.

## Relevance to the build

- **Answers "FPS against a Ryzen 5 7600" only on an RTX 5090:** the 5500X3D averages 6% above the 7600 at 1080p (video 271, same data as video 272), which backs the build D row in `cpu.md`.
  The open item asks for the pairing beside an RX 9070 GRE; the creator expects the gap to vanish with a GPU of that class, which is not measured (inference).
- **Cooler cost:** the creator's advice to budget a R$ 150-200 air cooler for the 5500X3D matches build D's Hyper 212 3DHP at R$ 169.99 (`cooler.md`).
- **Left open:** no °C or gaming watts are spoken, so "gaming power and temperature on a single tower at high ambient" stays open; video 272 has the °C figures on a 360 mm AIO.
