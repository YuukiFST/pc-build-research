# 286 · Gamers Nexus: ASRock AM5 boards and dead CPUs, BIOS 3.15 to 3.40 tested

- **Channel:** Gamers Nexus (Steve Burke)
- **Title:** Exploding AMD CPUs | Investigating ASRock's Murderboards
- **URL:** https://www.youtube.com/watch?v=bmoN6D1roXM
- **Date:** 2025-09-30 (51 min)
- **Transcript:** `sources/transcripts/20250930_exploding-amd-cpus-investigating-asrock-s-murderbo_bmoN6D1roXM/`
- **Captions:** auto-generated (`en-orig`, unedited).
  "Hner", "Hessner" and "HNER" are the German host Hetzner; "Taika City" is Tech Yes City; "Andy" in the AMD statement is AMD; "Quazar Zone" is Quasarzone; "ASUS sports" in the vendor split reads as ASUS; "PVT" is PPT.
  The captions say the old PPT limit was "270% higher at 1000 watts"; only the two limits (1,000 W and 270 W) are recorded.
  The unit of the "VDD miscellaneous S5 set to 75" BIOS value is not spoken.

## Summary

- GN spent 5 weeks and over 200 hours testing a viewer's board that had killed a 9800X3D, with HWiNFO and a 16-channel logic analyzer, and could not reproduce a failure.
- It concludes the failures are an ASRock problem of unknown cause, after six BIOS updates in nine months that did not stop them.

## Test bench

| Part | Model |
|---|---|
| CPU | Ryzen 7 9800X3D ("the most common for failures") |
| Board | ASRock B650 Steel Legend WiFi, the viewer's board that killed his CPU |
| Memory | Kingston DDR5-6000 on the board's QVL; later a 1.4 V DDR5-6000 EXPO kit to raise VDDIO_MEM |
| PSU | Thermaltake Toughpower GF3 850 W ("not particularly good, but it's fine") |
| GPU | not named; later swapped for one using more PCIe lanes |
| Logger | Saleae Logic Pro 16 (16 channels) on Vcore, VSOC, VDD_MISC and VDDIO_MEM, probed on the back of the board near the socket; HWiNFO64 (SVI3 TFN) |
| Frame | open vertical test bench |
| Peer review | Buildzoid (Actually Hardcore Overclocking) and unnamed industry engineers |

- The previous owner ran it 8-14 hours a day, 5-6 days a week, with sleep and hibernation after 15 minutes idle, overnight in sleep, rarely fully off.

## Timeline the video gives

| Date | Event |
|---|---|
| End of 2024 | ASRock Rack B650D4U failures reported (see below) |
| November 2024 | ASRock removed its DDR5 high-voltage option from several BIOSes, capping VDDIO_MEM |
| January 2025 | Users start reporting ASRock + 9800X3D failures; still happening at the video date |
| Early 2025 | ASRock first calls it a boot issue, then blames "debris" in a socket (the owner says it was melted pin pads); states "BIOS 3.20 is not related to the CPU damage issue" |
| February 2025 | ASRock privately sends users unreleased BIOSes, one named 3.1803 (as the captions spell it), pointing at VDDIO_MEM voltages |
| May 2025, Computex | ASRock tells GN it is PBO (TDC and EDC set too high), that BIOS 3.25 lowers them, that VSOC "has nothing to do" with it, and that it pays shipping both ways |
| 2025-08-29 | BIOS 3.40: "adjust VDDCR SOC voltage parameters", a new SOC fixed-voltage option, memory P-state disabled by default |
| Video date | "Six failed BIOS updates later"; nine months of failures |

## BIOS 3.15 vs 3.25 (PBO enabled, HWiNFO, fixed load, values after 5 minutes)

| Measure | 3.15 | 3.25 | Note |
|---|---|---|---|
| TDC, average | 112 A | 112.6 A | within margin of error |
| EDC, average | 114.6 A | +0.64 A (under 1%) | not a real change |
| TDC limit | 180 A | 180 A | unchanged although ASRock said it would drop |
| EDC limit | 250 A | 240 A | -10 A |
| PPT limit | 1,000 W | 270 W | the largest change, never mentioned by ASRock; a 9800X3D never draws near 1,000 W, even on liquid nitrogen |
| SOC voltage, default and PBO | about 1.02 V | 1.19 V | VSOC changed in a BIOS that ASRock said had nothing to do with VSOC |
| SOC voltage, EXPO | 1.19 V | 1.19 V | in line with AMD's EXPO behaviour |

- Package power, all-core Blender frequency and Cinebench single-thread frequency were the same in every BIOS tested.
- Most user reports did not have PBO enabled; an off-record AMD engineer: "PBO being the cause is TDC and EDC can be anything".

## BIOS 3.40, SOC fixed voltage

| Config | SOC voltage | SOC current |
|---|---|---|
| Default (fixed voltage off, LLC level 3) | about 1.09 V, occasionally 1.095 V | 10.8 A for 380 s, then 8.7 A (workload change) |
| Default + fixed voltage on | about 70 mV lower: 1.015-1.02 V | 9.8 A in the heavier part |
| EXPO (fixed voltage on automatically, set to 1.2 V) | mostly steady 1.19 V | about 13.7 A at start |
| EXPO + fixed voltage off | mostly steady 1.19 V | about 13.7 A at start |

- Excursions of 0.001 V are measurement noise.
- GN sees no change in behaviour, only in the absolute default voltage, and notes ASRock does not enable the option by default.
- A competitor's engineer told GN at Computex that the VSOC fluctuations Tech Yes City showed are normal.

## External probe vs software

| Rail | Logic analyzer above HWiNFO SVI3 TFN |
|---|---|
| Range, all rails | 30-50 mV |
| VSOC | 44 mV |
| VDD_MISC | 36 mV (closest) |
| Vcore | 47 mV (largest) |

- The external capture was downsampled 1 to 1,562,500 to line up with HWiNFO64.

## Power-state captures (logic analyzer)

| Event | Observation |
|---|---|
| Enter sleep (S3) | VDD_MISC, Vcore and VSOC drop to 0 V; VDDIO_MEM stays about 1.4 V; its peak-to-peak grows from 10 mV to about 35 mV, between 1.394 and 1.429 V (an AMD engineer calls this expected) |
| Wake from sleep | All rails jump to 800 mV for about half a second; a 2 ms VDDIO_MEM drop to 1.12 V every time; Vcore spike to 1.415 V, then about 1.2 V. Engineers told GN even 1.5 V is fine for a blip with little current |
| Hibernate (S4) | Rails step down in sequence (Vcore and VSOC, then VDD_MISC, then VDDIO_MEM); VDDIO_MEM peak-to-peak grows from 15 mV to 30 mV |
| Sleep to hibernate | Rails jump from 0 to 800 mV for half a second, then a 10 s ramp to write the hibernate file; same VDDIO_MEM drop; VDD_MISC about 1.13 V; Vcore 1.255 V, down to 650 mV, steps up to a brief 1.41 V, then 1.14-1.22 V; VSOC about 1.232 V; all rails to 0 V after the write |
| Load cycling (Cinebench R23 single-thread started and killed in a loop; almost 3 hours shown, 200 s and 150 ms zooms) | Vcore spikes toward 1.2 V and drops below 1.0 V repeatedly; VSOC spikes toward 1.24 V; nothing dangerous |

## Other findings GN calls inconclusive

| Finding | Figure |
|---|---|
| Wake and sleep glitches (monitor off without sleep, wake without monitor) | in several BIOS versions |
| VDD_MISC S5 set to 75 in BIOS | no voltage on VDD_MISC in any sleep state |
| Windows hibernate assessment | BIOS initialization took 14.7 s against a 4 s threshold |
| S3 image ID in AMD PBS firmware tab | 0 |
| HWiNFO report 3.15 vs 3.40 | memory timings changed; 3.15 showed no CLDO VDDG value |
| One hibernate click | mouse stopped working until replugged (possible USB dropout) |

## ASRock Rack and Hetzner (a separate issue, per GN)

| Report | Figure |
|---|---|
| ASRock Rack B650D4U and variants | boards stop booting with a "00" code, often after months of stable use; mostly reported around the end of 2024 |
| One user | "Out of 22 units installed, over 25% have failed" |
| Another user | replaced 20 motherboards |
| Another user (machine translation) | 42 defective B650D4U boards |
| Hetzner (custom ASRock boards, servers AX42, AX52, AX102) | January 2025: "design error on the main board"; mass exchange February to July 2025; servers ordered after 2025-01-09 not affected |
| Root cause a user heard from ASRock Rack | a BIOS-chip vendor; boards made Q1 to Q3 2024; new boards problem-free |
| CPUs in the rack failures | "typically occur with the 7000 series CPUs, so far at least"; some rack users say the issue has resurfaced |

- GN finds no strong evidence linking the rack and desktop issues.

## User reports by BIOS

| BIOS | Failures reported |
|---|---|
| 3.15 | yes |
| 3.20 | yes |
| 3.25 | yes; one user reports instability on a Ryzen 7000-series CPU on 3.25 |
| 3.30 | yes |
| 3.40 | recent Reddit posts |

- Sleep states appear in most failure reports.

## Reddit "9800X3D fails" form (user OAD; biased toward ASRock and toward failures)

| Measure | Figure |
|---|---|
| Responses | 25 in March 2025, over 280 at the video date |
| Vendor: ASRock | 81% |
| Vendor: ASUS | 37 failures, 13% |
| Vendor: Gigabyte | about 2.5% |
| Vendor: MSI | about 2.5% |
| Chipset: B850 | 103 |
| Chipset: X870 | 61 |
| Chipset: X870E | 60 |
| Chipset: B650 | 37 |
| Chipset: X670E | 11 (combined) |
| Most common board | ASRock B850I Lightning WiFi, 32 failures |
| Other boards | several X870 boards with 14 or more failures; very few B650E or X670E |
| Responses with a legible CPU batch | 197, in 25 unique batches, production week 41 of 2024 to week 15 of 2025 |
| Worst batch | CF2449PGE, 28 failures (14%) |
| Other high batches | CF2442PGY, CF2443PGY; three batches other than CF2449PGE at 18 or more each |
| Six batches | almost 60% of the failed CPUs |
| ASRock users giving a board serial | 114; 84% from five serial prefixes; nearly half start with HCM0XB1 |
| Visible damage | most report none; 10-20 report tarnished pads or small scratches |
| Common traits | AIO or high-end air coolers; 1.4 V EXPO kits |

- GN reads no chipset pattern: "the chipset may not be relevant"; older chipsets are under-represented by survivorship.
- An off-record AMD engineer and system integrators told GN ASRock has the highest failure rate when normalized for market share.

## CPU families named

- Desktop failures: Ryzen 9000-series, mostly the 9800X3D; GN calls them failures of "AMD 9000 series CPUs" and "AMD X3D CPUs".
- Ryzen 7000: named only for the ASRock Rack server failures and for one user's instability (not death) report on BIOS 3.25.
- No desktop Ryzen 7000 non-X3D death is named.

## Statements and advice

- AMD to Quasarzone (machine translation): "The issue is caused by some ODM BIOS not following the values given by AMD".
- GN assumes AMD keeps accepting RMAs for failed CPUs even when ASRock settings caused them.
- A viewer reports ASRock made him pay RMA shipping, against what ASRock promised GN; GN collects such cases at its RMA address.
- Advice: "If you don't have one and you're worried about it, then don't buy ASRock."
- For owners: consider not leaving the system idle for long or in sleep or hibernate; disabling sleep may help, but failures also occurred with sleep disabled.
- Next GN leads: ASRock's VDDIO_MEM implementation against other vendors, and boards from other vendors for comparison.

## Relevance to the build

- Bears on `analysis/motherboard.md`: it confirms the X3D builds' choice of a Gigabyte board.
  Failures continued through BIOS 3.40 as of September 2025, and GN advises worried buyers to avoid ASRock.
- Contradicts in part the line "A Ryzen 7000 non-X3D CPU is not named in the reports": GN names Ryzen 7000-series CPUs in the ASRock Rack server failures and in one instability report, though not in the desktop deaths.
- Build B's ASRock B850M Pro-A with a Ryzen 5 7600X: no 7600X failure is reported, and the B650/B850 chipset spread suggests the board family, not the chipset, matters (inference from GN's chipset counts).
- Answers in part the open item "ASRock AM5 boards: the newest BIOS and whether CPU failures continue": up to BIOS 3.40, yes; later BIOSes are outside this video (see video 287 and video 78, which is newer).
- Leaves open: the root cause, a failure rate normalized by sales (only off-record claims), and any measurement at high ambient temperature.
