# 116 · Gamemax GX600 600 W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench)
- **Title:** REVIEW DA FONTE GAMEMAX GX600 - NA LINHA DE FOGO!
- **URL:** https://www.youtube.com/watch?v=blT2A8FTLUc
- **Date:** 2023-11-21
- **Duration:** 1:15:50
- **Format:** live stream
- **Test starts at:** about 00:11:10 (600 W load applied, "vamos pros testes aqui"); first look at about 00:15:06; formal 10-minute readings at about 00:26:16; overload runs 00:40:00-00:44:21; teardown from about 00:54:12. Found in transcript (approximate).
- **Transcript:** `sources/transcripts/20231121_review-da-fonte-gamemax-gx600-na-linha-de-fogo_blT2A8FTLUc/`
- **Caption note:** auto-generated Portuguese captions without punctuation. Several numbers are cut ("tá com 8..." for the 100% efficiency). Much of the bench data was shown on screen and only partly spoken; readings not spoken aloud are missing from this note.

## Unit under test

| Item | Value |
|---|---|
| Model | Gamemax GX600 (new GX series) |
| Wattage | 600 W |
| Efficiency rating | 80 Plus Gold (must reach 87% at 100% load, 115 V) |
| Other box claims | "Certificação Gamer" seal on the back of the box (mocked by the creator as meaningless); full range input; active PFC |
| MTBF / safety | Not stated for the GX600. A viewer asked whether the GX600 "runs 100,000 hours and has IEC"; the creator's answer attributes 100,000 hours and IEC certifications to the NP brand (see Other topics), not to this unit. |
| Modularity | Native (non-modular) cables, a lower-cost Gold design (compared with the XPG Kyber approach) |
| PCIe cables | Two PCIe cables, each with split connectors (a plus vs the Corsair CV650, which has one) |
| CPU cable | Split EPS, 4+4 |
| Accessories | Power cord, screws; no cable sleeves or screwdriver (unlike the GX850) |
| Topology | Active PFC; synchronous rectification on a vertical PCB; DC-DC with solid capacitors. The creator also says "regulação em grupo" once, then "ela é dcdc"; the teardown description supports DC-DC. |
| Primary capacitor | Nichicon 105°C (tier 1) |
| Secondary capacitors | Shengxin ("Shang X"/"Sheng X", green, low-cost) electrolytics plus solid aluminum polymer capacitors |
| Fan | Low-cost fan, described as "brushless" and a sleeve ("mancal") type; the creator would prefer at least rifle bearing |
| Protections seen | Fuse, full EMI filter, relay, NTC thermistor (inrush protection), varistor (MOV) |
| Warranty | Not stated |
| Price | A viewer (Nerd Importados) said he posted an offer at R$ 369 (Nov 2023); the post reads as being about this GX600 but does not name the model |
| Sample origin | Sealed retail unit; serial number and seal shown. Who bought it is not stated (TecLab's viewer fund, led by João Cavalete, buys units for these tests). |
| Context | Gamemax said its new series is built under a contract that fixes the component tier, so internals cannot be swapped for worse ones. TecLab says buyers have to police that themselves. |

## Test setup

- Load tester, oscilloscope, power analyzer, thermal camera on the hottest component (TecLab's "hotspot" method, unlike Cybenetics, which measures inlet and outlet air).
- Input: 115 V; ambient 25°C (25 ± 1°C chamber).
- Procedure: 100% load for about 10 minutes, 110% load, then beyond-spec overload to find the power reserve and whether the unit shuts down, loses control or blows.
- Not done: load regulation across load steps, inrush, hold-up, crossload, 90 V input, hot-box, fan-off tests (the creator says these are aggressive tests Aris of Cybenetics recommended; 25°C is "an easy ambient" and 40-45°C would be much harder).
- TecLab cutoffs: 12 V ripple 60 mV (tolerance up to about 65-66 mV), minor rails 35 mV; ATX allows 120 mV / 50 mV.

## Results

### 100% load (600 W, 115 V, 25°C)

| Measurement | Value |
|---|---|
| Output power | 600-601 W |
| Efficiency | Above the 87% Gold threshold, "between Gold and Platinum, closer to Platinum" (exact figure cut by the captions) |
| Power factor | 0.999-0.9999 (spoken as 99.9% and 99.99%) |
| 12 V voltage | Slightly above 12 V on all 12 V lines (12.11 V spoken at 110%) |
| 5 V voltage | 4.95-4.99 V |
| 3.3 V voltage | "On the dot" (value not spoken) |
| 12 V ripple | 57-59 mV, settling at 58.5 mV (under the 60 mV cutoff, "passed scraping by") |
| 5 V ripple | About 10 mV |
| 3.3 V ripple | Well under 35 mV (value not spoken) |
| 5 VSB ripple | 14 mV |
| Cable temperature | 32-33°C |
| Hottest component | 84-85°C |

### 110% overload (660 W)

| Measurement | Value |
|---|---|
| Output power | 660 W (briefly 662-670 W while setting; one accidental shutdown when Jackson pressed the wrong button, not a fault) |
| Efficiency | Still Gold (value not spoken) |
| Power factor | 0.999 |
| 12 V voltage | 12.11 V, all lines close to nominal |
| 12 V ripple | 62-64 mV, 64.3 mV, settling at 63.7-63.8 mV (within TecLab's tolerance band) |
| 3.3 V ripple | 11.1 mV |
| 5 V / 5 VSB ripple | Low (values not spoken) |
| Hottest component | 90-92°C (91.6°C spoken) |

### Beyond-spec overload (power reserve)

| Load | Overload vs 600 W | 12 V ripple | Efficiency | Note |
|---|---|---|---|---|
| 737-750 W | 25% | 72 mV | 87% (still Gold) | Voltages good; "better than the CV650 at 25%" |
| 800 W | 33% | 76 mV | not spoken | Ripple holding |
| 860 W | 43% | 90 mV | 85% | |
| 894 W | 49% | not spoken | not spoken | Ripple waveform starting to get erratic |
| 901 W | 50% | 100-101 mV | 84% (Bronze level) | |
| 960 W | 60% | 112 mV | 82.x% (captions: "82 82 e8") | Still inside ATX ripple limit |
| 977-985 W | 64% | 125 mV | not spoken | Past the ATX 120 mV limit |
| 994-1000 W | 66.6% | not spoken | not spoken | Shut down (protection), did not burn |
| Restart at 960 W | 60% | not spoken | not spoken | Turned on again; hottest component about 120°C (an earlier "98-something" reading was spoken; a "129" figure is also in the captions, unclear) |

## Teardown and build quality

- Input: small PCB at the AC socket with a coil, two Y capacitors, one X capacitor and the fuse; two more Y capacitors under the socket; two more X capacitors on the main board. Full EMI filter.
- Relay for switching, NTC thermistor, varistor (MOV).
- Shielded PFC coil; bridge rectifier on a heatsink.
- Primary: Nichicon 105°C bulk capacitor, tier 1 ("top", "excellent quality").
- Secondary: synchronous rectification on a vertical PCB, DC-DC with solid aluminum polymer capacitors, Shengxin electrolytics (green), plus a solid capacitor helping with ripple.
- Good soldering; many SMD parts on the top side. The PCB maker reads as "All layer" in the captions (unclear name).
- Weak points: low-cost fan and low-cost secondary electrolytics. The creator notes Shengxin "seems to be in every PSU now"; the problem is only when a better part is swapped for it later (as with the MSI unit discussed in other lives).

## Other topics covered

- Gamemax background: earlier GX850 test, where the Gamemax representative Rodrigo Zardo ("Caramujo") watched; jokes about his R$ 1.90 donation; the GX850 had "a tragic ending" but "a very good result" and was recommended.
- XPG: representative Anderson was in the studio; a separate live on the XPG Kyber / Core Reactor component change followed. The creator says all Core Reactor units TecLab tested behaved very well at the time.
- Corsair: the CV650 had 93 mV ripple at 100% and only one PCIe cable; the CX series was "much better" than CV; an older Corsair unit without OCP is still "very good".
- Split cables: a viewer's RTX 3080 on a CV650 with one split PCIe cable works but is not ideal; use separate cables when possible.
- Overclocking can add 200-300 W (13900K with a 7900 XTX or 4070 as examples), which is why TecLab tests overload.
- Johnny Guru (former Corsair) is quoted: a PSU must be able to run at 100% load for its whole life.
- Gigabyte PB 550B bought by the viewer fund is delayed in shipping.
- The creator apologizes for having mocked the brand as "Knup" in an earlier live (the Mercado Livre best-seller 500 W unit shown in video 117); the name is "NP", and the brand claims 100,000 hours (about 11.5 years) and IEC electrical and electromagnetic safety certifications. Asked whether the GX600 beats the NP, he would not say it is lesser, because NP has IEC.

## Creator's conclusions

- Verdict: **approved without any problem** in the instrument tests; "surprised positively".
- Efficiency was the strongest point, closer to Platinum than Gold, even at 110% load.
- Ripple (58.5 mV at 100%) was the weakest measured point but barely moved under overload: 63.8 mV at 110%, 72 mV at 25%, 101 mV at 50%.
- One of the largest power reserves TecLab has seen: it delivered about 1000 W (66%) before a clean shutdown, then restarted.
- Caveats: low-cost fan and low-cost secondary capacitors; Nichicon primary, DC-DC and good layout are positives.
- At a normal 400-600 W load the unit will run cooler, with less ripple and less wear.
- The only possible complaint would be price, and TecLab does not judge price. The result covers this unit only.

## Relevance to the build

- Inference: a 600 W Gold unit with this much headroom covers a Ryzen 5 7600 (~90 W) plus a 140-310 W GPU (about 300-450 W total) at 50-75% load.
- Inference: two PCIe cables (each split) let a 2x8-pin card use two separate cables.
- Inference: 85°C hotspot at 25°C ambient leaves more thermal margin for a 40°C room than the GP 650 (104°C, video 115) or Pylon 650 (128°C, video 118).
- Inference: at about R$ 369 (viewer report, Nov 2023) it was one of the best-value units TecLab tested, but the sleeve fan and cheap secondary capacitors are the parts most likely to age fast in heat.
