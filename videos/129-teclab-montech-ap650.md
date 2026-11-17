# 129 · Montech AP650 650 W (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali, with Jackson on the bench)
- **Title:** REVIEW DA FONTE MONTECH AP650! CUSTO X BENEFÍCIO OU BOMBA? VLW GUIGA GAMES!
- **URL:** https://www.youtube.com/watch?v=CCgLxM5z9U0
- **Date:** 2023-12-08
- **Duration:** 43:38
- **Format:** live stream
- **Test starts at:** 00:08:10, where Ronaldo says the test started at 16:18 (clock time) (found in transcript).
- **Transcript:** `sources/transcripts/20231208_review-da-fonte-montech-ap650-custo-x-beneficio-ou_CCgLxM5z9U0/`
- **Caption note:** auto-generated Portuguese. Much of the bench data is shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.

## Unit under test

| Item | Value |
|---|---|
| Wattage | 650 W |
| Efficiency rating | 80 Plus White (80% promised). Ronaldo says White units would not even get Cybenetics approval, which starts at Bronze-level 82%. |
| ATX | Promises the ATX standard (ATX 3.x not mentioned) |
| Modularity | Ronaldo says "cables modular" once, but the teardown describes fixed flat cables; the auto-captions leave it unclear. |
| 12 V rails | Single 12 V rail |
| Topology | Group regulation, single-layer PCB with wire jumpers |
| Primary capacitor | "Jicon/Gicon" brand, 85°C, Tier 4 |
| Secondary capacitors | "Jicon/Gicon" |
| Fan | Sleeve bearing |
| Protections seen | Thermistor, full EMI stage, MOV, fuse |
| Rectifier | Small heatsink with simple thermal paste |
| Cables | Flat, 18 AWG. One CPU cable with split, one PCIe cable with split (only one PCIe cable on a 650 W unit) |
| Power cord | Brazilian-standard cord included |
| Serial | Ends in 586; matches box and unit. Barcode prefix 886 (Taiwan). |
| Warranty | Not known by the presenter |
| Price | Not known by the presenter |
| Sample origin | Sealed retail unit bought and sent by Guiga Games |

## Test setup

- TecLab load bench, oscilloscope, thermal camera (hot-spot method; other labs use intake/exhaust delta).
- Ambient 24.7°C (TecLab standard 25°C ± 1°C; 80 Plus allows 18-28°C).
- Input 115 V (the harsher of TecLab's 115 V and 230 V conditions: double the current).
- 100% load (650 W) for 10 minutes (the standard asks 15; TecLab found nothing changes after 9-10 min), then 110% (715 W) as the mandatory engineering margin, then a power-reserve run to see if the unit shuts down.
- Cut lines: ATX allows 11.4-12.6 V on 12 V, 120 mV ripple on 12 V and 50 mV on 3.3 V, 5 V and 5VSB. TecLab uses 11.7 V and 60 mV on 12 V, 35 mV on minor rails.
- Short-circuit not tested.

## Results

### 100% load (650 W, 115 V)

| Metric | Value |
|---|---|
| Efficiency | above 80%, "almost Bronze" (exact value not spoken) |
| Power factor | 99.9% |
| 12 V | 11.75 V |
| 3.3 V, 5 V | close to nominal |
| 12 V ripple | close to 100 mV right after power-on, about 100 mV after 10 min (inside ATX, outside TecLab's 60 mV) |
| 5 V ripple | below 30-35 mV |
| 3.3 V ripple | below 35 mV |
| 5VSB ripple | OK |
| Cable temperature | 37-39°C |
| Hot spot | 141°C |

### 110% load (715 W, 115 V)

| Metric | Value |
|---|---|
| 12 V ripple | exceeded ATX's 120 mV already at 680 W (under 5% overload); about 150 mV at 715 W |
| 12 V | 11.66 V (below TecLab's 11.7 V cut) |
| Minor rails ripple | about 25 mV, below 30-35 mV |
| Efficiency | dropped (value garbled in the captions) |
| Cable temperature | 45°C |
| Hot spot | 159°C, rising to 166, 167 and 174°C before the load was cut |

### Overload / OPP (after a cool-down at a lighter profile)

| Load | Overload | Observation |
|---|---|---|
| 720 W | 11% | Ripple lower while the unit is cool, then passes 120 mV again as it heats |
| 803 W | 24% | Running |
| 830 W | 27% | 12 V ripple 216-230 mV; 12 V still above 11.4 V |
| 860 W | 32% | Ripple 408 mV; 12 V 11.48 V then below 11.4 V (11.3, 11.2, 11, 10 V) |
| Beyond | — | No shutdown: the load raises current, the PSU drops voltage, power stops rising. Test stopped. |

## Teardown and build quality

- Sleeve-bearing fan; cheap rectifier heatsink and simple paste explain the heat.
- "Jicon" 85°C primary capacitor, among the cheapest on the market; high ESR. Ronaldo repeats that Brazil needs 105°C capacitors.
- Group regulation, single-layer PCB with jumpers, traditional components, SMD parts underneath.
- Some reworked solder joints, including a correction on the PFC coil and a resoldered capacitor; nothing that compromises safety.
- Insulating plastic sheet and anti-static foam present.

## Other topics covered

- Long explanation of why ATX is lenient: Intel considers 120 mV ripple the point where harm starts and 11.4 V still safe; ATX 3.0 keeps the 120 mV limit but tightens power excursion for the new connectors.
- "80 Plus is not quality, only an efficiency certification", tested at a loose 18-28°C, and costs over R$ 30,000 to certify.
- A Montech Bronze model tested earlier had colourful (red/yellow) cables and higher efficiency; the AP650 has neater flat cables.
- An earlier PSU's serial number did not match its box; this one matches.
- Chat: a Corsair AX1600i ("x1600 I") is a top-certified design but not worth buying today, because it is the old standard; buy one with the new connector standard instead.
- Channel reach fell with daily PSU lives; lives will be held when time allows.

## Creator's conclusions

- **Not approved** by TecLab: 12 V ripple about 100 mV at 100% load and excessive temperature (141°C at 100%, 174°C at 110%).
- Ronaldo stresses the brand is not lying: it delivers what the box promises (80% efficiency, 12 V above 11.4 V, ripple under 120 mV at 100%).
- Power reserve was better than expected (27% before 12 V fell below 11.4 V), so dimensioning is not the main problem; ripple suppression and heat dissipation are.
- "Not a bomb", but not a quality unit; with better ripple suppression and cooling it could have been approved.

## Relevance to the build

- Inference: a 141°C hot spot at 24.7°C ambient leaves no margin for a 40°C room, and 85°C capacitors age fast in that heat. Avoid for this build.
- Inference: a single split PCIe cable is a poor fit for a 250-310 W GPU with two 8-pin inputs.
