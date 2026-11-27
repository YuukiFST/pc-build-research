# 278 · Lock Gamer Hardware: Ryzen 7 5800X3D against the Core i5-14600K (RTX 4090)

- **Channel:** Lock Gamer Hardware
- **Title:** RYZEN 7 5800X3D vs i5 14600K: QUAL COMPENSA? LADO A LADO em GAMES, PREÇO, CONSUMO na RTX 4090
- **URL:** https://www.youtube.com/watch?v=T9Q8zXkhAWk
- **Date:** 2023-12-27 (19 min)
- **Transcript:** `sources/transcripts/20231227_ryzen-7-5800x3d-vs-i5-14600k-qual-compensa-lado-a_T9Q8zXkhAWk/`
- **Captions:** auto-generated Portuguese (`pt-orig`), translated into English here.
- **Related notes:** the same channel's 5800X3D on DDR4 against DDR5 CPUs (video 154, 2026) and 14600K against 5500X3D (video 277); HUB's 5800X3D vs 14700K on DDR4 (video 22).

**This is a platform comparison: the 5800X3D runs DDR4, the 14600K runs DDR5 only.**
No DDR4 result for the 14600K is measured.
The two CPUs also sit on different coolers, so the creator says the temperatures are not directly comparable.

## Test setup

| Item | AM4 | Intel |
|---|---|---|
| CPU | Ryzen 7 5800X3D (8 / 16, 105 W TDP) | Core i5-14600K (14 cores / 20 threads; "a 13600K with a little more clock") |
| Board | X570 (the auto-captions cut the brand) | Z690 |
| Memory | Kingston Fury Renegade DDR4-3600 (3200 is the officially supported speed) | Kingston Fury Renegade DDR5-6000 |
| Cooler | MasterLiquid ML240L V2, 240 mm AIO (name as captioned "ml 240 lv2") | AORUS Waterforce X 360, 360 mm AIO |

- Shared: Cooler Master V850 Gold V2 PSU, Kingston Fury Renegade 2 TB SSD, RTX 4090.
- 1080p.
- Memory capacity and timings are not spoken.
- Power figures are for the whole system.
- Ambient is not stated.

## Productivity

| Test | 14600K | 5800X3D |
|---|---|---|
| Blender (time) | 1:41 | 2:50 |
| Cinebench multi (version not spoken) | 9,205 | 5,589 |
| Cinebench single (version not spoken) | 783 | 579 |

## Games, 1080p, RTX 4090 (average / 1% low FPS)

| Game (preset) | 14600K | 5800X3D | Notes |
|---|---|---|---|
| A Plague Tale (the auto-captions cut the subtitle) | **221** / 135 | 194 / **139** | |
| Call of Duty Modern Warfare II (multiplayer) | 291 / 223 | **340 / 238** | |
| Control | 240 / 139 | 240 / **153** | both hit the game's 240 FPS cap |
| Cyberpunk 2077 (medium, no RT) | **202 / 153** | 193 / 143 | |
| Fortnite | **360 / 254** | 272 / 198 | |
| Horizon (a console port; the auto-captions cut the title) | 229 / 161 | **267 / 182** | |
| Red Dead Redemption 2 | 178 / **136** | **190** / 132 | |
| Spider-Man Remastered | 175 / **131** | **181** / 126 | |
| Starfield | **104 / 89** | 84 / 71 | |
| The Last of Us Part I (the auto-captions call the CPU "147k"; context says 14600K) | **150 / 96** | 126 / 75 | |
| **Average (10 games)** | **215 / 153** | 209 / 146 | "a very tight win" for the 14600K |

## Temperature and power

| Measure | 14600K (360 mm AIO) | 5800X3D (240 mm AIO) |
|---|---|---|
| CPU temperature, Cyberpunk 2077 | 63°C peak | about 66°C average |
| CPU temperature, Blender | 83°C | 74°C |
| System power, games | "practically the same" (no watts spoken) | |
| System power, Blender | 285 W peak | 200 W |

- The creator says that on equal 240 mm AIOs the 14600K tends to run a little hotter; neither ships with a box cooler; a 240 mm AIO should be enough for either in games.

## Creator's conclusions

- In games the two are close; which wins depends on the game (the 5800X3D in MW II, Horizon, Control's lows; the 14600K in Fortnite, Starfield, The Last of Us).
- For gaming right now the 5800X3D is the better value because AM4 boards are cheap, even a B350 or X370 after a BIOS update.
- The 14600K is the more balanced choice for work plus play, and LGA1700 lets a buyer start on DDR4 (for example a B660 without overclocking) and upgrade within 12th-14th gen.
- From the 5800X3D, the only way up is a new platform with DDR5.
- Check BIOS support when buying a used board for either CPU; Intel boards more often have BIOS flashback without a CPU.

## Relevance to the build

- **Answers in part the i5-14600K/KF open item against a 5800X3D:** FPS at 1080p (215 / 153 against 209 / 146 over 10 games), Blender temperature (83°C) and gaming temperature (63°C on a 360 mm AIO) are measured, but with the 14600K on DDR5-6000, not DDR4-3200, and on an RTX 4090 in 2023 (video 278).
  This agrees with the `cpu.md` line "matches the 5800X3D in games on fast DDR5".
- **Heat:** the 14600K's gaming temperature (63°C) on a 360 mm AIO sits near the 5800X3D's 66°C on a 240 mm AIO; under all-core load the 14600K reaches 83°C even on the 360 mm AIO (video 278), which at 40°C ambient leaves little margin (inference).
- **Left open:** 14600K FPS on DDR4-3200, its gaming watts, and B760M DDR4 VRM tests.
- Data is from December 2023; BIOS, Windows and game patches have changed since.
