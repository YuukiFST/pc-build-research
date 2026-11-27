# 322 · Hardware Unboxed: AMD EXPO Ultra Low Latency memory at G.Skill, Computex 2026

- **Channel:** Hardware Unboxed (Tim)
- **Title:** AMD Ultra Low Latency Memory Boosts Gaming FPS, G.Skill Validates Tighter Timings!
- **URL:** https://www.youtube.com/watch?v=eAmcDfiQbiY
- **Date:** 2026-06-06
- **Duration:** 10 min
- **Transcript:** `sources/transcripts/20260606_amd-ultra-low-latency-memory-boosts-gaming-fps-g-s_eAmcDfiQbiY/`
- **Captions:** auto-generated (`en-orig`). "Expo ULL" and "Expo UL" are both EXPO Ultra Low Latency; "GSA 1.3.0.1" is AGESA 1.3.0.1; "tRFI" is tREFI; "CU DIMM" is CUDIMM.
- **Sponsor:** none spoken.
- A booth tour at Computex 2026 with no benchmark of its own: every performance number is AMD's or G.Skill's claim, repeated by the creator.

## What EXPO Ultra Low Latency is

A new memory profile standard in the EXPO 1.2 update.
It lets module makers write tighter sub-timings into the SPD, so the timings load on any validated motherboard through EXPO instead of relying on the board maker's presets.

| SPD setting | Change | Effect, as explained |
|---|---|---|
| tREFI (refresh interval) | "drastically increased" | fewer mandatory refreshes, more time serving CPU requests; "a massive contributor to lower latencies" |
| tWR (write recovery) | lowered | faster move from a write to a precharge |
| tRRD_S (RAS-to-RAS delay, short) | lowered | faster consecutive row activations within the same bank group |
| VDDP voltage | locked by the module maker | keeps the Ryzen memory controller stable on the tighter sub-timings |

## Claimed numbers

| Item | Value | Source of the number |
|---|---|---|
| Memory latency reduction at sweet-spot speeds | about 5 to 7 ns | AMD (as relayed) |
| Ryzen memory controller sweet spot | 6000 to 6400 MT/s | Hardware Unboxed's past testing |
| Intel memory scaling | gains beyond about 8000 MT/s | Hardware Unboxed |
| Gaming gain over previous EXPO, non-X3D CPU | +4% across a wide range of games; the example CPU is captioned "Ryzen 7 7900X" (the 7900X is a Ryzen 9 part; the captions or the speaker misname it) | AMD claim, also shown by G.Skill |
| Gaming gain on X3D CPUs | "next to no improvement" for most games | creator's inference, since X3D CPUs are not memory-sensitive |
| Gains of 10 to 15% seen in other claims | measured against base JEDEC speeds, "not a relevant comparison" | creator's warning |
| BIOS needed | AGESA 1.3.0.1 or later (captioned "GSA 1.3.0.1") | AMD |

## G.Skill EXPO ULL kits shown

| Kit | Speed | CL |
|---|---|---|
| 1 | DDR5-6000 | CL26 |
| 2 | DDR5-6000 | CL28 |
| 3 | DDR5-6000 | CL30 |
| 4 | DDR5-6000 | CL36 |

- The gain lives in the secondary and tertiary timings, not in CL.
- G.Skill told the creator these four kits are tuned for compatibility more than for outright performance; other makers may ship more aggressive kits validated on only a handful of boards.
- No price given for any kit.

## Other products at the booth

| Product | Details |
|---|---|
| G.Skill Neo X RGB | matte white, matte black and gloss ("piano") black; the vivid orange and green and the gloss white shown last year are not coming to market |
| Actively cooled DDR5 (with Cooler Master) | needs a four-DIMM board and fits only two modules, so it does not work on the two-DIMM boards overclockers use; a slimmer low-profile version for two-DIMM boards is in development; sold through Cooler Master kits, not by G.Skill directly |
| DDR5-10933 kit | 48GB (2x24GB) CUDIMM on a Core Ultra 5 250K Plus; probably gear 4, which "kills your latency", so likely slower in games than kits already tested; good for bandwidth only |
| DDR5-8000 four-rank CUDIMM | 2x128GB = 256GB, the four-rank support added by the updated Intel 200-series CPUs; price not set yet |
| DDR5-8800 Intel Xeon system | 768GB of memory |

## Creator's conclusions

- EXPO ULL is "one of the few actually interesting announcements" AMD made at Computex 2026.
- Expect about 4% in games on a non-X3D Ryzen, and next to nothing on an X3D.
- The creator plans to test it; this video measures nothing.
- AM4 owners holding on to DDR4 may find it useful if DDR5 prices fall; he makes no promise that they will.

## Relevance to the build

- **No effect on the current picks:** every EXPO ULL kit shown is DDR5-6000, while builds A, B and C use DDR5-5200 CL40, and the +4% is AMD's claim over previous DDR5-6000 EXPO kits, not a measurement.
- An EXPO ULL DDR5-6000 kit would widen the gap a non-X3D build loses on DDR5-5200 CL40 (12-17% when CPU-bound, videos 145, 167, 168) by up to the claimed 4% more; on an X3D it should add next to nothing (creator's inference, consistent with video 168).
- Using it needs a BIOS on AGESA 1.3.0.1 or later; boards on older BIOS versions cannot load the profile.
- No Brazilian price or availability for these kits yet.
- Open: an independent test of EXPO ULL against standard EXPO on a Ryzen 5 7600-class CPU.
- Related notes: video 283 (DDR5-6000 CL36 vs CL30 vs CL26 vs 5200 CL40), video 166 (DDR5-8000 vs 6000 CL26 on Zen 5), video 167 (manual Zen 4 tuning).
