# 277 · Lock Gamer Hardware: Core i5-14600K against the Ryzen 5 5500X3D

- **Channel:** Lock Gamer Hardware
- **Title:** i5 14600K HUMILHA o RYZEN 5 5500X3D?
- **URL:** https://www.youtube.com/watch?v=EJuIgjOPSgA
- **Date:** 2025-12-18 (20 min)
- **Transcript:** `sources/transcripts/20251218_i5-14600k-humilha-o-ryzen-5-5500x3d_EJuIgjOPSgA/`
- **Captions:** auto-generated Portuguese (`pt-orig`), translated into English here.
- **Related notes:** the 5500X3D game results repeat video 272's (except the averages, see below); video 278 is the same channel's 5800X3D vs 14600K test; video 22 tests the 14600K on DDR4.

**The 14600K runs DDR5 here, not DDR4.** The DDR4 discussion is the creator's reasoning, not a measurement.

## The CPUs (as the creator lists them)

| Item | Core i5-14600K / KF | Ryzen 5 5500X3D |
|---|---|---|
| Cores / threads | 14 / 20 (6 P-cores with Hyper-Threading, 8 E-cores) | 6 / 12 |
| Base / max boost | P-cores 3.5 / 5.3 GHz; E-cores boost to 4.0 GHz | 3.0 / 4.0 GHz |
| L3 cache | not spoken | 96 MB |
| Memory | DDR4 or DDR5 (one per board) | DDR4 |
| Box cooler | none | none |

- The KF is the same CPU without integrated graphics.

## Test setup

| Item | Intel | AM4 |
|---|---|---|
| Board | Z790 | X570 |
| Memory | 32 GB DDR5-6000 | 32 GB DDR4-3600 (the creator notes 3200 is the officially supported speed) |

- Shared: Corsair H150i 360 mm AIO, Corsair MP600 4 TB SSD, Corsair HX1500 PSU, RTX 5090 Founders Edition.
- 1080p; presets per game below.
- Power figures are for the whole system.
- Ambient is not stated.

## Productivity

| Test | 14600K | 5500X3D | Gap |
|---|---|---|---|
| Blender (time) | 1:46 | 3:58 | |
| Blender, system power | 305 W | 190 W | 60% more |
| Cinebench R24 multi | 1,368 | 631 | 117% |
| Cinebench R24 multi, system power | 305 W | 195 W | 56% more |
| Cinebench R24 single | 121 | 88 | 38% |
| Cinebench R24 single, system power | 145 W | 130 W | 12% more |

## Games, 1080p, RTX 5090 (average / 1% low FPS)

| Game (preset) | 14600K | 5500X3D | Gap spoken |
|---|---|---|---|
| Alan Wake 2 (low) | 139 / 102 | 140 / 95 | about equal; 14600K better lows |
| Counter-Strike 2 (medium) | 516 / 192 | **585 / 208** | 5500X3D +12% / +8% |
| Cyberpunk 2077 (medium, no RT) | 163 / 115 | **191 / 138** | 5500X3D about +15% |
| Oblivion Remastered (medium) | **132 / 99** | 115 / 85 | 14600K +15% |
| Fortnite | **348 / 289** | 325 / 264 | 14600K +7% / +9% |
| Horizon Forbidden West | **169 / 113** | 144 / 98 | 14600K +17% / +15% |
| Indiana Jones and the Great Circle (medium, no RT) | **259 / 205** | 246 / 194 | 14600K +5% / +6% |
| Starfield (medium) | **114 / 94** | 102 / 82 | 14600K +13% / +15% |
| Star Wars Outlaws | **110 / 79** | 85 / 56 | 14600K +29% / +41% |
| The Last of Us Part II (medium) | **180 / 133** | 126 / 98 | 14600K +43% / +36% |
| **Average (10 games)** | about 203 / 142 | about 206 / 132 | spoken as "3% on the average in favour of the 14600K and 8% on the low"; the spoken averages put the 5500X3D 3 FPS ahead on average |

- The 5500X3D's average here (206 / 132) differs from video 272's (208 / 135): video 272 has 11 games including Black Ops 6, this video has the same 10 without it.

## Power and temperature in games (same H150i)

| Measure | 14600K | 5500X3D |
|---|---|---|
| System power, gaming average | 505 W | 407 W (24% less) |
| CPU temperature, Cyberpunk 2077 | 78°C | 62°C |

## The DDR4 question (creator's reasoning, not measured)

- Hardware Unboxed and others have shown gains from DDR4 to DDR5 on Intel, depending on speed and latency.
- Supposing the 14600K on DDR4 loses 10% instead of winning by 3%, it is still an excellent CPU because the board choice is flexible (hypothetical figure).
- DDR4 should become dearer than DDR5 over time; DDR5 kits carry over to a later platform.
- An existing i5-12400F owner on a good H610 or B660 can drop in a 14600K; for productivity use a B660 with good VRM heatsinks rather than an H610.
- Upgrade path on LGA1700: 14700K and 14900K.

## Prices spoken

- The 14600K has fallen into the price range of a Ryzen 7 5700X, a 5600 and the 5500X3D in Brazil (December 2025); no figure is spoken.
- If the 14600K's price rises, consider a 7500F, 7600 or 8400F on AM5 instead.

## Creator's conclusions

- In games the two are about level; the 5090 at 1080p exaggerates both sides' wins.
- With an RTX 5060, 5060 Ti, RX 9060 XT or Arc B580 either CPU is enough, even at higher resolutions with an RTX 5070 or 5070 Ti.
- For 3D rendering or core-heavy work the 14600K/KF is "unbeatable" value right now.
- The 14600K runs hotter and draws more; a 240 mm AIO or a good air cooler handles it.
- The 5500X3D is not a cool CPU either: on a 240 mm AIO or a cheaper air cooler it will run hotter than on the 360 mm AIO used here.

## Relevance to the build

- **Answers in part the i5-14600K/KF open item:** gaming power (505 W against 407 W system) and temperature (78°C against 62°C in Cyberpunk on a 360 mm AIO) are now measured, but on DDR5-6000 and a Z790 (video 277).
  DDR4-3200 FPS and B760M DDR4 VRM tests stay open.
- **Against the 5800X3D:** here the 14600K ties the 5500X3D, which trails the 5800X3D by 14% (video 270), so the 14600K on DDR5-6000 is probably below the 5800X3D in this game set (inference).
- **Heat in a 40°C room:** 16°C more than the 5500X3D on the same AIO and about 100 W more at the wall make the 14600K the harder CPU to cool (video 277); on an air cooler at 40°C ambient the margin is unmeasured (inference).
- **5500X3D temperature:** 62°C in Cyberpunk on a 360 mm AIO, matching video 272's 62°C gaming average.
