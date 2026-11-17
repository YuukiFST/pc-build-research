# 65 · RX 9060 XT on PCIe 3.0 / 4.0 / 5.0, 8GB vs 16GB

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Radeon RX 9060 XT PCI Express 3.0, 4.0 & 5.0 Comparison (8GB vs. 16GB)
- **URL:** https://www.youtube.com/watch?v=7LhS0_ra9c4
- **Date:** 2025-06-11
- **Transcript:** `sources/transcripts/20250611_radeon-rx-9060-xt-pci-express-3-0-4-0-5-0-comparis_7LhS0_ra9c4/`
- **Captions:** auto-generated (`en-orig`). The captions write "960 XT" for 9060 XT, "F125" for F1 25, "Valgard" for Dragon Age: The Veilguard.

## Test setup

- Main system: Ryzen 7 9800X3D. PCIe mode set manually in the BIOS (3.0, 4.0, 5.0), everything else unchanged, to isolate PCIe bandwidth when the card spills into system memory.
- RX 9060 XT 8GB tested on PCIe 3.0, 4.0 and 5.0 (x16, all 16 lanes).
- RX 9060 XT 16GB tested **only on PCIe 3.0**, on purpose: the creator says 16GB on the slowest bus is the more impactful comparison.
- Extra run: Ryzen 7 5800X3D (AM4), limited to PCIe 4.0, with DDR4-3600.
- Context from the creator: his earlier 9060 XT 8GB review also ran a Core i7-8700K (PCIe 3.0, DDR4) with "pretty shocking" results. Short 30-60 s benchmark passes can miss VRAM problems (e.g. Halo Infinite ultra at 1080p/1440p needs extended play; textures go missing without showing in graphs).
- No prices are given in the video.

## Benchmarks (9800X3D)

16GB is always on PCIe 3.0. Percentages are as the creator speaks them; "vs" names the reference.

### F1 25, very high preset (second-highest preset)

Resolution not spoken for this test; the next test says "again at 1440p with quality upscaling", which suggests the same (inference).

| Config | Avg FPS | 1% low | Creator's % |
|---|---|---|---|
| 16GB, PCIe 3.0 | 73 | 51 | 111% faster than 8GB on PCIe 3.0 |
| 8GB, PCIe 5.0 | 60 | not spoken | 18% slower than 16GB (avg), 22% lower 1% low |
| 8GB, PCIe 4.0 | 42 | not spoken | 30% below 8GB PCIe 5.0 |
| 8GB, PCIe 3.0 | 35 | not spoken | 17% below PCIe 4.0, 42% below PCIe 5.0, 53% slower than 16GB on PCIe 3.0 |

### F1 25, high preset, 1440p, quality upscaling

The creator calls high "three presets off the highest preset" (he also called very high the second-highest; recorded as spoken).

| Config | Avg FPS | 1% low | Creator's % |
|---|---|---|---|
| 16GB, PCIe 3.0 | 190 | 156 | vs 8GB PCIe 3.0: almost 50% higher avg, 63% higher 1% low |
| 8GB, PCIe 5.0 | not spoken | not spoken | 11% slower than 16GB |
| 8GB, PCIe 4.0 | 149 | not spoken | further 12% below PCIe 5.0 |
| 8GB, PCIe 3.0 | not spoken | not spoken | another 13% below PCIe 4.0 |

### Monster Hunter Wilds, ultra preset, 1440p, quality upscaling

| Config | Avg FPS | 1% low | Creator's % / note |
|---|---|---|---|
| 16GB, PCIe 3.0 | over 60 | not spoken | twice the 8GB on PCIe 3.0 |
| 8GB, PCIe 5.0 | not spoken | 2 | more bandwidth raised the avg but lowered the 1% low (more stutter) |
| 8GB, PCIe 4.0 / 3.0 | not spoken | not spoken | "doesn't work on 8 GB" at these settings |

### Spider-Man 2, 1440p with upscaling (preset not spoken)

| Config | Avg FPS | 1% low | Creator's % |
|---|---|---|---|
| 16GB, PCIe 3.0 | 112 | 66 | 26% faster avg and 38% faster 1% low than 8GB PCIe 5.0 |
| 8GB, PCIe 5.0 | not spoken | not spoken | - |
| 8GB, PCIe 4.0 | not spoken | not spoken | 20% below PCIe 5.0; 16GB at least 58% faster avg, 74% faster 1% low |
| 8GB, PCIe 3.0 | 52 | not spoken | further 27% below PCIe 4.0; 16GB at least 115% faster avg, 175% faster 1% low |

### Ratchet & Clank: Rift Apart, very high preset, 1440p, quality upscaling

| Config | Avg FPS | 1% low | Creator's % |
|---|---|---|---|
| 16GB, PCIe 3.0 | 128 | 97 | vs 8GB PCIe 3.0: 103% faster avg, 155% faster 1% low |
| 8GB, PCIe 3.0 | not spoken | not spoken | - |
| 8GB, PCIe 4.0 | not spoken | not spoken | 30% above PCIe 3.0; 16GB still 56% faster |
| 8GB, PCIe 5.0 | not spoken | not spoken | further 32% above PCIe 4.0, "very usable"; 16GB still about 20% faster |

### Indiana Jones and the Great Circle (preset and resolution not spoken)

| Config | Avg FPS | 1% low | Creator's % |
|---|---|---|---|
| 16GB, PCIe 3.0 | 135 | 113 | vs 8GB PCIe 3.0: 200% faster avg, 223% faster 1% low |
| 8GB, PCIe 3.0 | 45 | not spoken | - |
| 8GB, PCIe 4.0 | 65 | not spoken | 44% above PCIe 3.0, still under half of 16GB |
| 8GB, PCIe 5.0 | not spoken | not spoken | further 42% above PCIe 4.0, "good"; 16GB still 47% faster |

### Dragon Age: The Veilguard, ultra preset, 1440p with upscaling

| Config | 16GB (PCIe 3.0) lead over this config | 1% low |
|---|---|---|
| 8GB, PCIe 3.0 | 174% | "a disaster" on 8GB in every mode, no number spoken |
| 8GB, PCIe 4.0 | 70% | same |
| 8GB, PCIe 5.0 | 31% | same |

## 5800X3D (AM4, PCIe 4.0, DDR4-3600) vs 9800X3D

| Case | Result |
|---|---|
| 16GB, any game tested | Virtually identical on 5800X3D and 9800X3D; GPU-compute limited at these settings |
| 8GB, PCIe 4.0, game not named in the captions | 16GB lead: 27% on 9800X3D, 44% on 5800X3D; the 8GB lost a further 11% on AM4, likely from the slower DDR4-3600 |
| 8GB, PCIe 4.0, Ratchet & Clank | Avg much the same on both CPUs; 1% lows, already bad on 9800X3D, worse on 5800X3D |

The game for the 27% / 44% comparison is not named in the transcript. It matches no 9800X3D PCIe 4.0 margin above exactly, so it is left unassigned.

## PCIe lanes

| Link | Total bandwidth (as spoken) |
|---|---|
| PCIe 4.0 x16 | about 64 GB |
| PCIe 4.0 x8 | 32 GB, same as PCIe 3.0 x16 |

- Many budget boards drop the primary slot to x8 (x8/x8) when anything is installed in the secondary slot. The captions say "secondary PCIe x6 slot" and "time 8 x 8"; the slot width is garbled, read as x8/x8 sharing.
- Units: the creator says "GB"; per-second rate is implied (general knowledge: GB/s, both directions combined).

## Creator's conclusions

- Never run out of VRAM on a PCIe 3.0 system, even with all 16 lanes. PCIe 4.0 fares a lot better, but even PCIe 5.0 cannot always avoid serious hits.
- In virtually every game the 8GB 9060 XT was unusable on PCIe 3.0. F1 25 on the high preset was the only exception, and still well behind the 16GB.
- At best, an older, slower CPU on PCIe 3.0/4.0 matches the 9800X3D results; more often the 8GB vs 16GB gap grows.
- You never want PCIe bandwidth to limit performance; the only guarantee is enough VRAM. 16GB looks enough today and for the card's realistic lifespan; 8GB is not.
- Full 16 lanes do help the 8GB 9060 XT. Next video: RTX 5060 Ti 8GB on PCIe 3.0/4.0, which has only eight lanes.

## Relevance to the build

- **Pick the 9060 XT 16GB, not the 8GB, for 1440p on any of the repo's platforms.** On PCIe 4.0 (the AM5 B850 or AM4 B550 slot) the 16GB was 56-70% faster in Ratchet & Clank, Spider-Man 2 (58%) and Veilguard (70%), and the 8GB lost another 11% on the DDR4 5800X3D in one test.
- **AM4 alternative (5700X3D on B550):** the 5800X3D run is the closest proxy (inference: same Zen 3 X3D platform, PCIe 4.0, DDR4). The 16GB showed no loss there; the 8GB lost more. On a PCIe 3.0 AM4 board (general knowledge: B450/A520 run the GPU slot at 3.0) the 8GB is "unusable" in most games here.
- **AM5 B850:** a PCIe 5.0 x16 GPU slot narrows the 8GB gap (Ratchet ~20%, Indiana Jones 47%), but MH Wilds still had 2 FPS 1% lows on 5.0. Whether a given B850 board wires the x16 slot at 5.0 or 4.0 is board-specific (general knowledge); check before counting on it.
- **Avoid x8 slot sharing:** do not populate a slot that halves the primary GPU link on budget boards; an x8 PCIe 4.0 link equals PCIe 3.0 x16.
- Consistent with video 01: VRAM spill plus a narrower or slower bus is where the 8GB cards collapse.
- All tests are 1440p with upscaling or unspecified; no native 1080p numbers in this video. Lab temperatures are not discussed, so the 40°C ambient adds no direct constraint here.
- No prices; check BR prices for the 8GB vs 16GB gap before deciding.
