# 118 · XPG Pylon 650 W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench)
- **Title:** Teste da XPG Pylon 650W (os únicos do mundo ao vivo)
- **URL:** https://www.youtube.com/watch?v=rYYGf81CZIM
- **Date:** 2023-07-28
- **Duration:** 1:51:33
- **Format:** live stream
- **Test starts at:** about 00:52:51 (load applied, "teste serão em 115 volts"); unit chosen by poll at about 00:27:37, cable lengths measured at about 00:47:43; 10-minute readings at about 01:06:15; 110% at about 01:11:23; overload 01:24:03-01:28:10; teardown from about 01:28:10; comparison with Aris's review at about 01:34. Found in transcript (approximate).
- **Transcript:** `sources/transcripts/20230728_teste-da-xpg-pylon-650w-os-unicos-do-mundo-ao-vivo_rYYGf81CZIM/`
- **Caption note:** auto-generated Portuguese captions without punctuation; ripple comes out as "rico"/"repor"/"Hitler", several numbers are garbled ("120 minutos com 786 horas"). Much of the bench data was shown on screen and only partly spoken; readings not spoken aloud are missing from this note.

## Unit under test

| Item | Value |
|---|---|
| Model | XPG Pylon 650 W (650 Bronze, the non-top XPG line) |
| Wattage | 650 W |
| Efficiency rating | 80 Plus Bronze (82% at 100% load, 115 V; 85% at 230 V) |
| Cybenetics | Has a Cybenetics certification (no level spoken) |
| ATX 3.x / 12VHPWR | Not ATX 3.0 (ATX 3.0 discussed as a newer, stricter standard) |
| Modularity | Native (non-modular) cables |
| Topology | Active PFC (power factor 0.999); DC-DC module making 5 V and 3.3 V from 12 V |
| Primary capacitor | 105°C, "first line" brand (the brand name is garbled in the captions, "ponche"); value "470" (unit not spoken), matching Aris's review |
| Secondary capacitors | Elite electrolytics (tier 2, many 105°C) plus two polymer capacitors that TecLab reads as Capxon (captions: "caption", "third line"); Aris's unit listed Elite polymers there |
| Fan | Fluid dynamic bearing; brand garbled in the captions ("ronco Roar"), "a good cost-benefit fan seen in other PSUs" |
| Heatsinks | Single bridge rectifier on a solid (not slotted) heatsink; main heatsink is "just a flat aluminum plate", with thermal paste visible |
| Cables, 24-pin | 63 cm |
| Cables, CPU | One cable, split: one fixed 8-pin plus one 4+4; 66 cm to the first connector, 15 cm to the second |
| Cables, PCIe | Two cables, each with two connectors (four in total); 56-57 cm to the first connector, 15 cm to the second |
| Cables, SATA / Molex | Three cables, 15 cm between connectors, one ending in a floppy connector |
| Wire gauge | 18 AWG on PCIe and CPU |
| Accessories | Power cord, ATX mounting screws, multilingual manual (about 50 languages) |
| Warranty | Not stated |
| Price | Not stated |
| Sample origin | Sent by Guiga Games (a viewer/creator) with several other units "to test in your own time"; serial number shown. Whether it was a retail purchase is not stated. Picked by viewer poll (45%, 187 votes in the first minute). |

## Test setup

- Professional load tester, oscilloscope, variac to hold 115 V input, thermal camera on the hottest component.
- Input: 115 V; ambient 24.8-24.9°C (25 ± 1°C chamber).
- Procedure: 100% load for about 10 minutes (readings from 19:33 to 19:43 local time), then 110%, then beyond-spec overload.
- Not done: load regulation over load steps, hold-up, inrush, crossload 1/2, transient (done only in 8-hour professional tests, for example for King Power). TecLab reports stability at 100% and 110%, not regulation.
- The creator says testing at 40°C would be the correct condition for Brazil (cases in Rio de Janeiro or Mato Grosso reach 40°C or more), but there is no comparable reference, so TecLab follows 80 Plus conditions.
- TecLab cutoffs: 12 V ripple 60 mV (61-62 tolerated), minor rails 35 mV; ATX allows 120 mV / 50 mV and 11.4-12.6 V.
- The creator notes TecLab's shutdown/overload method does not fit ATX 3.0, which requires short excursions at 160-200% load; four ATX 3.0 units tested so far all passed.

## Results

### 100% load (650-651 W, 115 V, 24.8°C)

| Measurement | Value |
|---|---|
| Output power | 650-651 W |
| Efficiency | 82.9% (Bronze approved) |
| Power factor | 0.999 |
| Voltages | "Super good", close to 12 V, 5 V and 3.3 V |
| 12 V ripple | 80 mV right after start, then 78 mV; 78.1 mV average; readings of 78.4, 82 and 76 mV. **Above TecLab's 60 mV cutoff**, within ATX 120 mV |
| 5 V ripple | Below 35 mV (value not spoken) |
| 3.3 V ripple | OK (value not spoken) |
| Hottest component | 123-124°C, then 127-128°C |

### 110% overload (715 W)

| Measurement | Value |
|---|---|
| Output power | 715 W |
| Efficiency | "A little below" the Bronze threshold after an input adjustment, "within tolerance"; called approved (value not spoken clearly) |
| Power factor | 0.999 |
| Voltages | Very close to 12 V, 5 V and 3.3 V |
| 12 V ripple | 91.2 mV, then 94 mV (about 15% more than at 100%) |
| Hottest component | 128-129°C (little change from 100%) |

### Beyond-spec overload

| Load | Overload vs 650 W | 12 V ripple | Note |
|---|---|---|---|
| 300 W (reset) | n/a | 20 mV | Cooled unit at low load |
| 740 W | about 14% | not spoken | |
| about 786 W | 20-21% | about 120 mV (at the ATX limit) | Captions garbled ("120 minutos com 786"); "limit of power with ripple inside ATX" |
| Above about 21% | over 21% | 330 mV, then about 530-600 mV | Lost control: ripple over 0.5 V, 12 V voltage and current started to swing; the load tester saw the power drop |
| Then | n/a | n/a | Shut down only after losing control; survived and restarted (ripple 73 mV on restart, then zero) |

## Teardown and build quality

- DC-DC module for 5 V and 3.3 V clearly visible; full EMI filter; good solder; modern SMD-heavy design.
- Primary capacitor matches Aris's (Cybenetics / Hardware Busters) review; secondary Elite capacitors are tier 2 and "good".
- TecLab counted about 21 secondary capacitors (Elite 105°C plus two polymers) against 12 listed in Aris's review, and found two polymer capacitors that read as Capxon where Aris's description lists Elite. The creator could not tell whether parts are hidden under coils, whether Aris's description is wrong, or whether the unit differs; he calls it "a small difference" that may explain the higher ripple.
- Heat: the flat-plate heatsink and the solid bridge-rectifier heatsink explain the 128°C hotspot; slotted heatsinks would help.

### Comparison with Aris's review (read on stream)

| Item | Aris (Cybenetics) | TecLab unit |
|---|---|---|
| 12 V ripple | 56.7 mV (also "56-58" and "about 60" mentioned) | 76-82 mV at 100% (the creator later says "71", about 20 mV more; captions unclear) |
| Pros | Handles full power, good overall performance, good build quality for Bronze, fluid dynamic fan, full filtering, good cables | Agrees |
| Cons | Not modular; hold-up time under 17 ms; transient response not so good; loud above 450 W (Lambda noise rating); 12 V ripple could be lower | TecLab ignores noise (no anechoic chamber) and does not fail units on hold-up (16.67 ms is one cycle; a Super Flower Leadex 2000 W, 230 V only, also has under 17 ms) |

## Other topics covered

- Intro: visit of 13 affiliate-link influencers; TecLab's lab has four rooms (250 m²), 20+ PCs, four BGA stations, oscilloscopes, environmental chamber, two load testers; it earns nothing from YouTube.
- Galaxy (the creator's employer) is developing a PSU line with OEM King Power ("quem Power" in the captions), from 650 W Bronze to 1250 W; possibly a TecLab-branded unit someday.
- Galaxy AIO prices (planned): about R$ 299 (one fan), R$ 399 (two), R$ 499 (three).
- Galaxy warranty process for a viewer's dead-on-arrival RTX 4070 bought at Pichau: filmed unboxing, MODS diagnostics, tested in three PCs, freight refunded.
- A sponsored-look at a 27-inch 240 Hz IPS 1 ms monitor ("X" brand): R$ 999 at Pichau, R$ 1,239 at KaBuM (Jul 2023); two HDMI, DisplayPort; some backlight bleed.
- Viewer report: an XPG Core Reactor 850 W sagging to 11.5-11.6 V on 12 V and shutting the PC down, sent to RMA. The creator says that is within ATX (11.4 V) but bad for a good PSU.
- The creator claims XPG Core Reactor units are cheap now because XPG is clearing pre-ATX 3.0 inventory, not out of generosity.
- ATX 3.0: stricter; needs 60% (mandatory) or 70% (recommended) efficiency at very low load and must hold 160-200% power excursions for short times.
- 12VHPWR melting: TecLab maintains it is mostly bad installation (small contact area raises resistance and heat).
- Gamemax GP 650: TecLab recalls a 650 W Gamemax passing as a cost-benefit unit (video 115), and that later batches were reported with different components.
- Other PSUs in the poll: Cougar Atlas 600 W Bronze, Cooler Master 600 W Bronze, an "XRGB" 650 W Bronze, a "Rio Touro" 600 W (name as captioned).
- Units that shut down cleanly in past tests: Super Flower, Cooler Master, Pichau Nidus (ATX 3.0), and a unit captioned as "a líder" with Japanese capacitors, which the creator thinks CWT built (captions "ser WT"; the model name is unclear).

## Creator's conclusions

- Verdict: **partially approved**.
- Passed: voltage stability, efficiency (82.9%), power factor, ATX ripple limit; it barely changed between 100% and 110%.
- Below expectations: 12 V ripple about 78-80 mV (TecLab wants 60 mV or less) and a hot 128°C component at only 25°C ambient.
- No good shutdown supervision: it held about 20-21% overload in control, then ripple ran past 0.5 V before it shut down; it should shut down at about 20%. Not a fail criterion, a recommendation.
- Not "a bomb" and better than many units on the market; the result may be specific to this unit, which seems to differ from Aris's.

## Relevance to the build

- Inference: 128°C on the hottest part at 25°C ambient is the main concern for a 40°C room; at this build's 300-450 W (45-70% load) it would run cooler, but this is the least heat-tolerant of the four TecLab units in videos 115-118.
- Inference: two PCIe cables suit a 2x8-pin GPU; non-modular cabling is fine for a budget build.
- Inference: for the same money, the Gamemax GX600 (video 116) measured lower ripple, lower temperature and a larger reserve.
