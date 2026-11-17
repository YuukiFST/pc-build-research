# 108 · Gigabyte P750GM 750W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench and Burt; guest Bruno from the Tecno Arte channel)
- **Title:** Teste da fonte @GIGABYTE_Global #P750GM - (com Bruno da @tecnoart)
- **URL:** https://www.youtube.com/watch?v=jpCpLmU5joA
- **Date:** 2021-08-20
- **Duration:** 2:33:40
- **Format:** live stream
- **Test starts at:** about 00:34:07 (unit switched on at an 80 W warm-up profile); full 750 W load applied at about 00:52:30. Found in transcript (approximate).
- **Transcript:** `sources/transcripts/20210820_teste-da-fonte-gigabyte-global-p750gm-com-bruno-da_jpCpLmU5joA/`
- **Caption note:** auto-generated Portuguese captions. Many bench readings were shown on screen and only partly spoken; readings not spoken aloud are missing from the transcript.

## Context

The live was prompted by the 2021 Gigabyte PSU controversy.
Three days earlier, Gamers Nexus published a video showing many Gigabyte units exploding (general knowledge, not from the video: the affected family was the GP-P750GM / GP-P850GM).
Before that, Aris (Cybenetics director, Hardware Busters channel) had reported problems with these units and blamed the FET quality.
TecLab had already tested one earlier Gigabyte unit of this family, and it passed.
This live tests one Brazilian retail unit to see whether the units sold in Brazil show the problem.

## Unit under test

| Item | Value |
|---|---|
| Model / part number | Gigabyte P750GM |
| Wattage | 750 W |
| Rating | 80 Plus Gold (must reach 87% at 100% load, 115 V). No Cybenetics rating mentioned. |
| Modularity | Modular (modular panel on the main PCB) |
| Input range on label | 100-240 V |
| OEM | Not named. The creator says Gigabyte, like Corsair and EVGA, uses an OEM. |
| Topology | Active PFC, DC-DC for 5 V and 3.3 V, synchronous rectification on the secondary |
| Primary capacitor | Nippon Chemi-Con, 105°C, 680 µF, 400 V |
| Secondary capacitors | Solid capacitors; brand read as "Codes" / "C O D C" (the auto-captions may have mangled the brand) |
| Fan | 120 mm Yate Loon D12SH-12, hydraulic bearing |
| PCB | Same PCB as the 850 W model; PCB date mark 2020-07-30 |
| Protections | Shut down at about 895 W (about 19% over rating) without damage; creator thinks it was a thermal shutdown ("desligou calor, eu acho"). Protections listed on the box were not read aloud. |
| Cable lengths (box and quick measure) | CPU 60 cm; 24-pin 60 cm; PCIe 60 cm, with a 6+2 split 15 cm further |
| Warranty | Not mentioned |
| Price | Not mentioned |
| Sample origin | Bought sealed at a retail store with invoice (nota fiscal); serial and part number shown on camera |

## Test setup

- Ambient: TecLab standard 25 ± 1°C (stated band 24-26°C); 25.6°C at the start, 25.9°C at the end.
- Input: variac set to 115 V (it read 117 V when load was applied and was corrected to 115 V). The creator says 115 V is the harshest standard input; 90 V is used only for extreme tests (not done here).
- Equipment: two electronic loads ("test loaders"), an oscilloscope linked to the loader to read ripple per rail (12 V, 5 V, 3.3 V, 5VSB), a hacked FLIR E8 thermal camera, and an environment chamber with ±1°C control (shown, not used).
- Load table: Cybenetics software (TecLab is credentialed to use it), which gives the per-rail currents for 10% to 110% load.
- Procedure: 10 minutes at 100% (TecLab used 15 minutes before and saw no difference after 10), then 110% (the mandatory engineering margin), then a step-up "power reserve" test to see whether it shuts down, loses control or burns.
- Only stability at 100% was checked, not full 10-100% regulation, hold-up time, inrush current or crossload (named as deeper tests not done in this live).
- Cable length was not measured on the bench at first; the creator trusted the box values, then a quick check was done during teardown.

## Results

### Warm-up profile (80 W, about 10-11% load)

| Measurement | Value |
|---|---|
| 3.3 V and 5 V current | 2 A each |
| 12 V current | 1.28 A per 12 V line |
| Efficiency | 91.5% |

### 100% load (750 W, 115 V, 10 minutes)

| Measurement | Value |
|---|---|
| Actual load | 751.4 W ("Jackson stole a little") |
| 12 V | worst reading 12.14 V (slightly high, which the creator prefers to compensate cable drop) |
| 5 V, 3.3 V, 5VSB | close to nominal; values not spoken |
| Efficiency | "practically 89%" (88.9% read just before the overload); requirement 87% |
| Power factor | 99.6% (0.996) |
| Ripple 12 V | 24.25 mV at start, 24.5 mV after 10 minutes |
| Ripple 5 V | about 21 mV |
| Ripple 3.3 V | below 35 mV (value not spoken) |
| Ripple 5VSB | "about half" of the 35 mV cut-off (value not spoken) |
| Hotspot (thermal camera, rear, rectifier bridge area) | 85-87°C, after about 20 minutes on |
| Secondary side | 60-61°C; other areas about 50°C |

### 110% load (825 W, 115 V)

| Measurement | Value |
|---|---|
| Rail voltages | practically unchanged from 100% |
| Efficiency | still meets the Gold requirement (value not spoken) |
| Ripple 12 V | "almost the same" as at 100% (value not spoken) |
| Ripple 5 V | 22 mV |
| Ripple 3.3 V | 11 mV |
| Ripple 5VSB | 17 mV |
| Hotspot | 89, 90, 91, 91.9, 92.8°C (rise of about 5-6°C) |

### Power reserve test (step-up from 825 W, 115 V)

| Load | Overload vs 750 W | Reading spoken |
|---|---|---|
| 840 W | 12% | stable |
| 845 / 848 W | 13% | fan noise audible |
| 853 W | 14% | ripple 12 V 27 mV |
| 856 W | 14% | — |
| 860 W | 15% | efficiency 87.8%, rails OK |
| 868 / 872 W | 16% | — |
| 874 W | 17% | — |
| 885 / 888 W | 18% | rails checked |
| 892 W | 19% | ripple 12 V 30 mV |
| **895 W** | **about 19% ("quase 20%")** | **shut down**, ripple still 30 mV; no smoke, no damage |
| After restart | — | turned back on and held 882 W (the captions read "800 882 W") |

## Teardown and build quality

- Warranty seal was intact before opening (shown on camera).
- Input: X capacitor, switch, IC that discharges the capacitors at power-off, varistor (MOV), fuse, two coils, two X capacitors plus one more after the bridge, Y capacitors (two more under the bridge X capacitor). Complete EMI filter.
- Dual bridge rectifier on a heatsink with thermal paste (the creator stresses that some makers forget the thermal interface).
- Shielded PFC coil (reduces coil whine); PFC switchers and boost diode on a heatsink; thermistor and relay.
- Main transformer, separate 5VSB auxiliary transformer; primary-secondary isolation by optocouplers.
- Secondary: synchronous rectification with MOSFETs and tiny heatsinks; solid capacitors; DC-DC for 5 V and 3.3 V from the 12 V rail (explains the tight 12 V stability); more solid capacitors on the modular panel.
- The bulk capacitor was already discharged when opened (it does not hold charge, a good point).
- Good soldering, many SMD parts, "a complete little design".
- The capacitor colour in this unit (orange) differs from the units in the Gamers Nexus video; the creator says colour alone means nothing (see Other topics).

## Other topics covered

- **Gigabyte controversy:** the creator thinks the failures abroad were a batch problem; no maker survives a 40% RMA rate; Gamers Nexus had 10 units with 4 failing, apparently all from Newegg (creator not sure). He criticises Gamers Nexus for comparing capacitor colours without citing specs; he agrees with Aris that Gigabyte should have asked for the failed units. Units in Gamers Nexus reportedly failed below full load. He has seen no reports of exploding units in his 131,000-member Facebook group. Gigabyte may be running a recall (not sure).
- **Component substitution:** during the pandemic makers cannot always get the same part; replacing with the same tier (Nichicon to Chemi-Con or Panasonic) is fine; removing a varistor or downgrading capacitors is not.
- **80 Plus criticism:** test ambient 18-28°C (a 10°C spread), about US$6,000 per certification with two samples, no cable length, no component list, no ripple; a part number can change inside after certification (TecLab exposed a case in 2014 of a 2009 certification). Cybenetics lists internal components, so a swap can be reported.
- **TecLab criteria:** ATX allows 120 mV ripple on 12 V and 50 mV on 3.3 V / 5 V / 5VSB, and 11.4-12.6 V on 12 V; TecLab starts to dislike ripple above 60 mV on 12 V (likes under 30 mV), uses a 35 mV cut-off on small rails, and dislikes 12 V below 11.7 V. 110% is mandatory; the ideal is to shut down before ripple goes above 120 mV or voltages lose control.
- **Hotspot method:** TecLab measures the hottest point; Cybenetics measures air intake and exhaust delta. A high reading only matters if more load pushes it to collapse.
- **Arrhenius rule:** every 10°C cooler doubles an electrolytic capacitor's life.
- **Ambient temperature:** GPU reviews at Guru3D / TechPowerUp run at 20-22°C, while most of Brazil is above 30°C; a card rated 65°C there can sit at 80°C in a 40°C Mato Grosso room.
- **Extreme test reference:** 90 V, 110% load, 40°C in the chamber for 3 minutes is "absurdly intense"; most PSUs then blow up or push ripple to about 500 mV or 12 V to about 9 V.
- **Costs:** longer cables cost more and short cables ease efficiency; a 140 mm fan instead of 120 mm added US$2.50 per unit in a project TecLab worked on.
- **Fans:** sleeve bearing fans are unsuited to horizontal mounting and may fail around the warranty end. HDB/FDB explained (FDB was a Matsushita patent; HDB is a near copy). A viewer's Super Flower Legion HX was listed with an "HLB" fan but arrived with sleeve bearing; the creator calls it serious if confirmed.
- **TecLab seals:** no TecLab certification exists; free courtesy seals only on the Pichau Nidus (CWT-made, TecLab helped the design) and Terabyte SuperFrame. TecLab also helped BitFenix, Antec, XPG, Gamemax (which later got a Cybenetics-certified model). The creator worked 6.5 years at Corsair and runs Galax Brazil (a direct Gigabyte competitor).
- **Other PSUs from chat:** SilverStone Viva 550 "reasonable/decent", efficiency OK, ripple a bit higher than TecLab likes, worth it only at a good price (the 650 W version behaved the same). A Sharkoon unit did very well at 100/110% with a modern design but died after the power reserve test; an NZXT exploded the same day. Husky untested and not trusted yet. Asus TUF and Mymax 850 Gamer untested.
- **Burt on bench repair:** a PSU with fast OCP/OVP/OPP (he uses Super Flower) trips quickly and can save a GPU with a VRM fault.
- **220 V vs 110 V:** 220 V means less current, less heat, higher efficiency (example given: Bronze 82% at 115 V vs 85% at 230 V); keep the ground connection.
- **Misc:** new ATX12VO standard (12 V only) for efficiency; a PSU that keeps RGB lit after shutdown is not a defect; GPU BIOS mods may void warranty; "OC" GPUs can be pure marketing or real.

## Creator's conclusions

- **Approved.** The unit behaved honestly: good ripple, stable rails, efficiency near Platinum ("quase colou no Platinum"), and at about 19% over rating it shut down instead of burning.
- The verdict covers only this Brazilian retail unit and batch; the creator cannot speak for the failing batches abroad.
- It is "a decent Gold unit", not a top-tier PSU like the Super Flower Leadex III.

## Relevance to the build

- Inference: a 2021 sample; the GP-P750GM family is old and was the subject of a failure controversy, so it is not a first pick today even though this unit passed.
- Inference: 750 W at 89% efficiency at 25°C leaves a large margin for a Ryzen 5 7600 plus a 140-310 W GPU (about 250-450 W total).
- The hotspot of 85-87°C at 25°C ambient would sit roughly 15°C higher in a 40°C room (inference); the test did not run in the chamber, so hot-room behaviour is unknown.
- No price in R$ was given.
