# 117 · Corsair CV650 650 W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench; viewer-fund members João Cavalete, Natasha, Miguel and Maurício "Bumba" in the studio)
- **Title:** REVIEW DA FONTE CORSAIR CV650 - Decepcionou o TecLab mas passou no ATX...
- **URL:** https://www.youtube.com/watch?v=EYAY6LC8csM
- **Date:** 2023-11-16
- **Duration:** 1:17:40
- **Format:** live stream (the second live that day, after "Operação Lava Jato de Fontes" on methodology)
- **Test starts at:** about 00:17:09 (unit picked by poll and put on the bench, "fogo na boneca"); load running by about 00:24:25; a building power cut stopped the load tester at about 00:28:27 and the run restarted; 10-minute readings at about 00:40:24; overload runs about 00:51:37-00:53:21; teardown from about 00:54. Found in transcript (approximate).
- **Transcript:** `sources/transcripts/20231116_review-da-fonte-corsair-cv650-decepcionou-o-teclab_EYAY6LC8csM/`
- **Caption note:** auto-generated Portuguese captions without punctuation; brand names mangled ("recc" for HEC, "teapo"). The YouTube description is empty. Much of the bench data was shown on screen and only partly spoken; readings not spoken aloud are missing from this note.

## Unit under test

| Item | Value |
|---|---|
| Model | Corsair CV650 (CV series, Corsair's cost-benefit line that replaced the CX) |
| Wattage | 650 W |
| Efficiency rating | 80 Plus Bronze (82% at 100% load, 115 V) |
| Cybenetics | Certified about 3 years before (per the creator); internal components match that certification |
| ATX 3.x / 12VHPWR | Not claimed; ATX 3.0 discussed only in general |
| Modularity | Native (non-modular) cables |
| OEM | HEC (captions: "recc"), the company that owns Cougar |
| Topology | Active PFC (power factor 0.999); DC-DC for the 3.3 V and 5 V rails |
| Primary capacitor | Teapo 105°C |
| Secondary capacitors | Teapo (green), all of them |
| Fan | Yate Loon D12SH, sleeve bearing |
| Protections seen | Fuse, varistor, full EMI filter; OPP/shutdown worked on the bench |
| Cables | One PCIe cable with split connectors (only one); one CPU cable, split |
| Warranty | 3 years on the box |
| Price | Not given (the creator only says Corsair usually sells a little higher for the brand) |
| Sample origin | Bought by the TecLab viewer fund ("vaquinha", led by João Cavalete) from the store Megabyte Magazine via Mercado Livre; sealed, serial number and seal shown |

## Test setup

- Load tester, oscilloscope, power analyzer, thermal camera on the hottest component.
- Input: 115 V. The input drifted (spoken as "11.7" and "11.3", probably 117 V and 113 V) and was adjusted back to 115 V.
- Ambient: 24.5-24.6°C (chamber 25 ± 1°C).
- Procedure: 100% load about 10-12 minutes; the power cut forced a restart from a cooled unit, so the creator gave it extra minutes. Then 110% without cooling, then cooled ("profile 2") and stepped into overload.
- Not done: inrush, hold-up, crossload, transient (explained in the earlier "Operação Lava Jato de Fontes" live).
- TecLab cutoffs: 12 V ripple 60 mV (up to 65-70 mV tolerated), minor rails 35 mV; ATX allows 120 mV / 50 mV.

## Results

### 100% load (650 W, 115 V, 24.6°C)

| Measurement | Value |
|---|---|
| Output power | 650 W |
| Efficiency | About 2% above the 82% Bronze threshold, "closer to Silver than Bronze" (exact figure not spoken) |
| Power factor | 0.999 (99.9%) |
| Voltages | All very close to 12 V, 5 V and 3.3 V: stability approved |
| 12 V ripple | About 90 mV at first, 94 mV at the 10-minute reading; 93 mV quoted in the summary. **Fails TecLab's 60 mV cutoff**, passes ATX 120 mV |
| 5 V ripple | About 20 mV |
| 3.3 V ripple | 22 mV |
| 5 VSB ripple | 28 mV |
| Hottest component | About 86°C |

### 110% overload (715 W)

| Measurement | Value |
|---|---|
| Output power | 715-716 W |
| Efficiency | "Very good" (value not spoken) |
| Power factor | Fine (value not spoken) |
| Voltages | Stability "very good" |
| 12 V ripple | 101-103 mV |
| 5 V ripple | Below 35 mV |
| 3.3 V ripple | 24 mV |
| 5 VSB ripple | 30 mV |
| Hottest component | 111-112°C (captions: "111 11 112 ó é 112") |

### Beyond-spec overload (started from a cooled unit)

| Load | Overload vs 650 W | 12 V ripple | Efficiency | Note |
|---|---|---|---|---|
| 789-799 W | about 23% | in control | 82-82.1% | Voltages good |
| about 820 W | about 26% | 120 mV | not spoken | Last point inside the ATX ripple limit |
| about 825 W (power not spoken; 27% of 650 W) | 27% | 130 mV | not spoken | Shut down (protection), no loss of control |
| Restart at 863 W | 32-33% | not spoken | 80% | Shut down again; restarted fine afterwards |

## Teardown and build quality

- AC inlet PCB with two X capacitors, two Y capacitors and a coil, wired to the main PCB; varistor, fuse, full EMI filter.
- Two bridge rectifiers on one heatsink (with cut-outs for airflow); PFC coil; PFC and main switchers share a heatsink.
- Primary capacitor Teapo 105°C; secondary capacitors all Teapo (green). "Good capacitors"; Corsair kept the components it was certified with.
- DC-DC for 3.3 V and 5 V.
- Good solder, ground reinforcement traces, insulating sheet against the metal case, plastic air deflector.
- Fan: Yate Loon D12SH sleeve bearing (a well-known brand, used by MSI in an older model). Expected to be the first part to fail after the warranty; rifle bearing suggested.
- Single split PCIe cable called a flaw for a 650 W unit; the Pichau Nidus has two separate PCIe cables.

## Other topics covered

- TecLab viewer fund ("vaquinha") presented: buys popular units for testing. This batch: Gamemax GP 650 (introduced as 80 Plus Bronze), Rise Mode Atomic 600 W (no 80 Plus claim on the box), Corsair CV650, a "secret" best-seller 500 W unit from Mercado Livre (over 100,000 sales, voltage selector switch, promises over 70% efficiency; called "Knup"/"nup" here, renamed "NP" in video 116), a new Gamemax 650 (GX), and a Gigabyte P650B lost by the carrier.
- An MSI 650 W unit bought at KaBuM was opened off-air and confirmed to have changed components, as reported by André (PC Wizard); KaBuM contacted TecLab and is not to blame.
- ATX 3.0 is much stricter on efficiency and power excursions; ATX in general requires 12 V above 11.4 V and ripple under 120 mV.
- Overclocking can raise system power 250-350 W; use a PSU calculator (13900K with an RTX 4080 or 7900 XTX as examples).
- Split cables: for an RTX 4080 with three inputs, one separate cable plus one split works but separate cables are always better; avoid third-party extensions.
- Corsair warranty: the creator set up Corsair's Brazilian warranty system and worked there about 7 years; he has heard recent complaints about units sent abroad.
- A viewer's Corsair CX750F: the creator remembers the CX line as better than the CV and well built.
- Pichau Nidus 650L: "decent, well built, good supervision, good ripple", a cost-benefit unit that TecLab approved.
- Rant about Enel (São Paulo power utility) after the power cut.

## Creator's conclusions

- Verdict: **not approved by TecLab** because of the 12 V ripple (93-94 mV at 100%, 101-103 mV at 110%), though it **passes ATX** ("Corsair is not lying to you").
- Positives: efficiency well above Bronze, very good voltage stability, low temperature, minor-rail ripple fine, good Teapo capacitors that match the certification, clean shutdown around 27% overload without loss of control.
- Negatives: high 12 V ripple ("not clean energy", like hiss behind music), sleeve-bearing fan, one split PCIe cable.
- "I would not buy it for myself because of the ripple", but it will not damage a PC. He expected more from Corsair, especially since the brand charges more.
- If 12 V ripple had been at or under 60 mV it would have passed easily.

## Relevance to the build

- Inference: the CV650 is safe for a 300-450 W gaming system, but at Corsair's price premium the GX600 (video 116) measured lower ripple and a much larger reserve.
- Inference: one split PCIe cable is a limitation for a 2x8-pin 250-310 W GPU.
- Inference: 86°C hotspot at 25°C and 112°C at 110% leave reasonable margin for a 40°C room at this build's 50-70% load, but the sleeve fan will wear faster in heat.
