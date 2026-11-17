# 110 · Gamemax GX850 Pro 850W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench; guest Rodrigo Zardo, Gamemax Brasil commercial, nicknamed "caramujo")
- **Title:** REVIEW FONTE GAMEMAX GX850 PRO - A GENTE NÃO ACREDITAVA...
- **URL:** https://www.youtube.com/watch?v=fuLSzytGQnk
- **Date:** 2023-11-09
- **Duration:** 1:45:31
- **Format:** live stream
- **Test starts at:** about 00:24:55 (unit switched on, "logo que liga"); load ramp to 850 W read aloud at 00:27-00:28 (780, 796, 808 ... 850 W). Found in transcript (approximate, per-minute resolution).
- **Transcript:** `sources/transcripts/20231109_review-fonte-gamemax-gx850-pro-a-gente-nao-acredit_fuLSzytGQnk/`
- **Caption note:** auto-generated Portuguese captions. Many bench readings were shown on screen and only partly spoken; readings not spoken aloud are missing from the transcript.
- **Related:** the non-Pro GX 850 was tortured at 50°C / 90 V three weeks later in video 109, which also compares both units' internals and prices.

## Unit under test

| Item | Value |
|---|---|
| Wattage | 850 W |
| Rating | 80 Plus Gold (87% at 100% load, 115 V). No Cybenetics rating on this unit (the creator says Gamemax skipped Cybenetics here; in video 109 Gamemax says every GX is being sent to Cybenetics). Also a joke "Gamer" seal on the box. |
| Standard | ATX 3.0, PCIe 5.0 |
| GPU connector | Native 12VHPWR (no adapter needed) |
| Modularity | Full modular |
| Cables | White sleeved cables and white connectors; Brazilian-plug power cord. Jackson read 18 AWG on the cables and "166 awg" for the 12VHPWR cable (the auto-captions garbled it; most likely 16 AWG). |
| Accessories | Manual in Portuguese, Gamemax pouch, Gamemax screwdriver, velcro cable straps, a (probably antistatic) glove, sticker |
| Topology | Active PFC on its own PCB with SMD switchers (first time the creator saw this in person), SMD primary switchers, synchronous rectification, DC-DC module for 3.3 V and 5 V |
| Primary capacitor | Nichicon, 105°C ("first time I see a Gamemax with Nichicon") |
| Secondary capacitors | Teapo (Tier 2, "good capacitors") plus many solid aluminium capacitors; one small ChengX ("Sheng X") capacitor on the 5VSB circuit, criticised |
| Fan | Brushless, fluid dynamic bearing (FDB), 0.34 A, unknown brand logo |
| Protections | Did **not** shut down under overload: it died at about 1,080 W (about 27% over rating) with the active PFC stage collapsing; ripple stayed under control until then |
| Warranty | 3 years in Brazil (Rodrigo, Gamemax); viewers ask for 5 years for the Pro line, Gamemax says it is "fighting for it" |
| Price | Not given in this live. Video 109 says the Pro costs about R$ 130 more than the GX 850 at Kabum (GX 850 R$ 559 on 2023-12-01). |
| Availability | Launched days before the live; on sale at Amazon, Terabyte, Kabum (stock just arrived) and smaller Mercado Livre shops. First shipment of about 50 units sold in 10 minutes. |
| Sample origin | Sent through Gamemax / the João Cavalete group after influencers (e.g. Scandar) got units first; not bought at retail |

### Gamemax GX lineup (as described by Rodrigo)

| Model | Rating | Notes |
|---|---|---|
| GX 600 / 700 / 800 | 80 Plus Gold | Non-modular ("cabeadas") |
| GX 650 / 750 / 850 | 80 Plus Gold | Modular, ATX 2.x |
| GX850 Pro | 80 Plus Gold | ATX 3.0, PCIe 5.0 (this unit) |
| GX 1050 / GX 1250 | 80 Plus Platinum | ATX 3.0, delayed on another ship (the captions read "GX 150" and "GX 12250") |

Nine models in total; the GM line was discontinued.

## Test setup

- Ambient: TecLab standard 25 ± 1°C (stated band 24-26°C).
- Input: 114.5 V at the wall-side reading, treated as the 115 V standard ("the most aggressive").
- Load: 100% (850 W) for about 10-12 minutes, then 110% (935 W), then step-up power reserve test after letting it cool.
- Instruments: electronic loads with efficiency and power factor readout, oscilloscope for ripple per rail, thermal camera on the hotspot (TecLab method; Aris/Cybenetics measures air in/out delta instead).
- TecLab criteria: ripple 12 V "really good" below 30 mV; small-rail cut-off 35 mV. 110% overload is mandatory (Cybenetics and TecLab both use a 10% safety factor); the step-up test cannot fail the unit, it only shows whether it shuts down safely.

## Results

### 100% load (850 W, about 115 V)

| Measurement | Value |
|---|---|
| Efficiency | 87.8% after about 12 minutes (requirement 87%) |
| Power factor | 99.99% early, 99.9% at the end of the run |
| 12 V | worst reading 11.97 V; another reading 11.92 V |
| 5 V, 5VSB, 3.3 V | "very close to nominal" (values not spoken) |
| Ripple 12 V | 26.8-27 mV (below 30 mV) |
| Ripple 5 V | 14.9-15 mV |
| Ripple 3.3 V | 13 mV ("13 point something") |
| Ripple 5VSB | good (value not spoken) |
| Hotspot | 105, 110, 111°C |

### 110% load (935 W, about 115 V, about 20 minutes total under load)

| Measurement | Value |
|---|---|
| 12 V | worst reading 11.89 V (from 11.91 V) |
| Efficiency | fell to "almost 87%", just under the Gold figure while overloaded (exact value not spoken) |
| Ripple 12 V | about 30 mV |
| Ripple 5 V | about 15 mV |
| Ripple 3.3 V | about 14 mV |
| Ripple 5VSB | good (value not spoken) |
| Hotspot | 111-113°C (rise of only 2-3°C from 100%, read by the creator as "not near collapse") |

### Power reserve test (after cooling, step-up from 935 W)

| Load | Overload vs 850 W | Reading spoken |
|---|---|---|
| 950 W | 12% | — |
| 970 / 992 W | 14-17% | — |
| 1,000 W | 18% | ripple 12 V 32 mV; efficiency dropped a little |
| 1,025 W | 20% | "ripple well controlled"; further ripple figures read as "333" and "1443" are garbled by the auto-captions |
| 1,060 W | 24-25% | ripple figure read as "17" (unclear which rail) |
| **1,080 W** | **about 27% (said as 26-28%)** | **shut off with a sudden "burnt" noise and never turned on again**; ripple and voltages did not lose control before it died |

Cause stated at the end of the live: the **active PFC stage collapsed**.
The creator stresses that this failure is beyond what the product promises (850 W plus 10%).

### Not tested

Hold-up time, transient response, crossload, inrush, 10-100% regulation, 90 V and hot-box runs were not done in this live (the creator says a full test takes about 8 hours).

## Teardown and build quality

- Four Allen screws hold the fan grill.
- Input: PCB-mounted filter with a coil, two Y capacitors, two more Y capacitors inside, one X capacitor plus two more X capacitors, another coil and two more Y capacitors: a complete EMI filter; fuse; MOV; relay for inrush; dual bridge rectifier with its heatsink in between.
- Active PFC on a separate PCB with SMD switchers; the heatsink clamps around them with a central screw; shielded coil.
- Primary: Nichicon 105°C bulk capacitor; SMD primary switchers; compact vertical heatsink; main transformer.
- Secondary: synchronous rectification; Teapo capacitors and many solid aluminium capacitors; DC-DC module (3.3 V and 5 V from 12 V) with solid capacitors.
- Modular panel soldered directly to the main PCB, populated with capacitors on both sides (the creator explains this panel is why modular PSUs cost more than non-modular ones).
- Dual-layer PCB with SMD parts on both sides, no jumper wires, clean single-PCB layout, good soldering.
- Single criticism: one small ChengX capacitor on the 5VSB circuit among otherwise Teapo/Nichicon parts.

## Other topics covered

- **XPG meeting (00:01-00:05):** XPG held a meeting with the creator after a previous TecLab live about an XPG ATX 3.0 unit; TecLab never "certified" ATX 3.0; XPG showed CWT reports; the creator explains CWT is an OEM for many brands (Corsair included) and that "white label" is misused. Terabyte never contacted him.
- **Brand vs model:** a pass for one Gamemax model is not a pass for the brand; Corsair's CV is not a TecLab favourite; past Gamemax units differed inside between batches; Gamemax Brasil pushed for fixed batches and certified some models at Cybenetics.
- **Gamemax box art:** the creator jokes that Gamemax copied the Galax (his company) box art with the hooded figure.
- **Overclock risk:** a 9900K with a 2080 Ti went from about 400 W to 900 W with an overclock; a 14900K with a 4090 and FurMark could overload this PSU, which is why TecLab runs the step-up test. An NZXT unit earlier also failed to shut down.
- **Warranty:** "lifetime" warranties that require shipping to Taiwan are useless; a product bought with a Brazilian invoice deserves an invoiced replacement in Brazil. He mentions a Corsair RMA controversy (units sent from abroad) and EVGA doing the same with GPUs.
- **110 V vs 220 V efficiency:** same power needs double the current at 110 V, so more heat and lower efficiency, and thicker wiring.
- **Cable gauge:** 16 and 18 AWG are normal; 20 AWG is thin and cheap.
- **Chat answers:** XPG Core Reactor vs GX850 Pro: prefers the ATX 3.0 unit because of native 12VHPWR and stricter requirements, though the Core Reactor is "a very good product" on the old standard. Gamemax GP line is simpler and more popular. A GX 750M buyer is told the creator only vouches for tested models. Pichau Nidus 850 "passed with honour". A viewer's EVGA SuperNOVA 750 died after 4 months (called a fluke; RMA approved). Corsair "x1600" (captions unclear, probably the AX1600i) is a top unit TecLab uses. Transient tests have been done in past lives; surge tests at low voltage were done with a UPS in an older video. No Clamper products have ever been sent to TecLab.
- **Equipment:** TecLab is importing a 78 kg, 1 m tall machine (help from Pichau and Dux); Gamemax now has its own lab, and Jackson helped ground its load tester.
- **Gamemax rear CPU fan ("CC"):** patented fan behind the CPU backplate, shipped with some Gamemax cases.

## Creator's conclusions

- **Approved.** "Passed with honour": efficiency above Gold, ripple under 30 mV on 12 V, stable rails at 100% and 110%, and the best Gamemax design he has seen (Nichicon primary, Teapo secondary, DC-DC, SMD PFC, clean modern layout).
- Two suggestions, not reasons to fail it: replace the lone ChengX 5VSB capacitor, and tune the supervision (OPP/OTP/OCP) so it shuts down at about 15-20% overload instead of dying at about 27%.
- He tested a single unit from one batch; another unit could shut down or behave worse, and the result does not cover other Gamemax models.

## Relevance to the build

- Inference: for a Ryzen 5 7600 (~90 W) plus a 140-310 W GPU (about 250-450 W total), this 850 W unit runs at roughly 30-55% load, far from the 1,080 W failure point.
- Inference: the hotspot of 105-111°C at full load in a 25°C room is high; in a 40°C room it would be higher, but at half load the margin is large. Video 109 shows the sister GX 850 surviving about 18 minutes at 90 V and 50°C before dying, which supports the platform's thermal headroom at normal loads.
- Inference: the missing over-power shutdown matters if the build is ever overclocked hard or paired with a much bigger GPU later.
- Native 12VHPWR and ATX 3.0 make it a candidate if a future RTX 40/50-series GPU with that connector is planned; price is about R$ 690 (inference: R$ 559 + about R$ 130, from video 109, December 2023).
