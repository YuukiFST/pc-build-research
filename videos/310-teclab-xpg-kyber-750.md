# 310 · XPG Kyber 750W "SuperFrame" (TecLab live test)

- **Channel:** TecLab (Ronaldo hosting, Jackson on the bench and teardown)
- **Title:** REVIEW DA FONTE SUPERFRAME KYBER 750W -A MAIS PEDIDA! TEAM VAQUINHA ENVIOU PRA GENTE!
- **URL:** https://www.youtube.com/watch?v=lsKHwpaeOYs
- **Date:** 2023-11-07
- **Duration:** 115 min
- **Format:** live stream
- **Test starts at:** about 0:25:26, when the 750 W profile is applied and the ambient is read (found in transcript); the first shutdown is at about 0:31:38, the 825 W run at about 0:44:04, the teardown from about 0:52:06.
- **Transcript:** `sources/transcripts/20231107_review-da-fonte-superframe-kyber-750w-a-mais-pedid_lsKHwpaeOYs/`
- **Caption note:** auto-generated Portuguese captions.
  The model comes out as "kaiber" / "kiber" / "kyber", the sub-brand as "super frame", "teapo" is Teapo, "Sheng x" / "xeng x" is ChengX, "caption" / "capon" is Capxon.
  Most bench readings were on screen; only the spoken ones are recorded here.
  The 5 V and 3.3 V voltages at 750 W are cut by the captions ("dos 125 3.35 vsb").
- **Disclosure:** the unit was bought by a viewer crowdfunding ("vaquinha") organised by João Cavalete and sent to TecLab; TecLab says it earns nothing from the test.
  Ronaldo says he left Corsair in 2017 to join Galax's board and prefers Galax; at 1:39:30 he asks a viewer buying an RTX 4080 to buy a Galax.
  TecLab was planning its own "TecLab Edition" 550/650 W units at the time (0:16, the later Galax TecLab Edition of videos 93 and 94).

## Unit under test

| Item | Value |
|---|---|
| Model | XPG Kyber 750 Gold, boxed as "Kyber SuperFrame" |
| Wattage | 750 W |
| Rating | 80 Plus Gold and Cybenetics Gold (Cybenetics report dated 2023-08-18, listed under Adata XPG); no Cybenetics seal on the box or on the TerabyteShop listing |
| SuperFrame branding | Not on the 80 Plus or Cybenetics listings; Ronaldo reads it as a marketing deal between XPG and SuperFrame |
| OEM | CWT, per the Cybenetics report (0:54:48, 1:26:06) |
| ATX version | ATX12V printed on the box, **not ATX 3.0**; the 12VHPWR connector is there without the ATX 3.0 power-excursion requirements (spotted by Jackson, 1:45:59) |
| 12VHPWR | Native 600 W cable ("PCI Express 5.0") |
| Modularity | Non-modular (native cables) |
| Primary capacitor | **Teapo (Elite), 85°C**, touching the heatsink; the TerabyteShop listing says 105°C; the Cybenetics report says 85°C (1:29:48) |
| Secondary capacitors | ChengX electrolytics (low cost) and Capxon solid polymer (tier 3) |
| PCB | **Single-sided with jumper wires**; the Cybenetics report lists "double sided" |
| Topology | DC-DC, synchronous rectification |
| EMI and protection parts | 2 X capacitors, 4 Y capacitors, fuse, varistor, thermistor, relay ("complete EMI filter") |
| Fan | Martec, fluid dynamic bearing; size not stated |
| Warranty | 5 years (60 months on the TerabyteShop listing) |
| Price | Not stated; called "very cheap" for a 750 W Gold unit |
| Sample origin | Retail unit, box not sealed, bought by viewers; sold at TerabyteShop |

## Test setup

- TecLab bench with a programmable load ("test loader"), oscilloscope, power analyser and thermal camera.
- Ambient 25.2°C; input adjusted to 115 V (read as 114 and 116 V while adjusting).
- Procedure planned: 10 minutes at 100% load (80 Plus asks for 15), then 110% load, then a ramp until shutdown.
  The unit could not complete the first step, so no ramp was run.
- TecLab ripple lines: 60 mV on 12 V (ATX allows 120 mV), 35 mV on the minor rails (ATX 50 mV).
- TecLab does not test at 40°C; Ronaldo says a 40°C test "is what should be done" and the unit would do "much worse" there (0:44:33).
- Hold-up, transient, inrush and crossload tests are described as done only for manufacturers (about 8 hours per unit); none was run here.

## Results

### 100% load (750 W), 115 V, 25.2°C

| Reading | Value | Time |
|---|---|---|
| 12 V | 12.02 V | 0:25:42 |
| 5 V, 3.3 V | the auto-captions cut them | 0:25:42 |
| Power factor | 0.988 ("almost 0.99") | 0:27:56 |
| Efficiency at start | 88.2-88.3% ("more than 88", from memory) | 0:44:33 |
| Efficiency after about 8 minutes | 87.7% | 0:30:23 |
| Efficiency at 10-11 minutes | "87 point something" | 0:44:33 |
| 12 V ripple | about 60-68 mV ("around 68", "66", "around 65") | 0:36:14, 0:42:54 |
| 5 V ripple | 29-30 mV | 0:36:45 |
| 3.3 V ripple | 24 mV | 0:36:45 |
| 5VSB ripple | "almost 50 mV", called bad | 0:36:52 |
| Hotspot | 147°C, 152°C, 150°C at the shutdowns | 0:34:17 |
| First shutdown | After about 11-12 minutes at 750-751 W (powered on at 17:06 on the lab clock) | 0:31:38, 0:34:04 |
| Shutdowns at 750 W | Repeated: shut down, restarted, shut down again, at least three times | 0:31:38-0:35:29 |

- TecLab reads the shutdowns as the over-temperature protection (OTP): the load and current had not changed, the unit was hot, and it kept tripping after the load was lowered.
- The 12 V ripple is "close to our cut line, nothing wonderful, nothing scary"; Ronaldo calls it "in disagreement" with TecLab's 60 mV line rather than risky.

### Reduced load (about 700 W)

| Reading | Value | Time |
|---|---|---|
| Load | 700 W asked; "678" also read (the auto-captions cut the context) | 0:37:21 |
| 12 V ripple | "60, dropped a little" | 0:37:21 |
| Outcome | Shut down again on heat | 0:37:21 |

### 110% load (825 W), after cooling down

| Reading | Value | Time |
|---|---|---|
| Efficiency | 87% at start, then "86 and something" before the trip | 0:50:06 |
| Power factor | "good", number not spoken | 0:45-0:48 |
| 12 V ripple | 69-70 mV, "almost unchanged" | 0:48 |
| Hotspot | Rising, 138-139°C, then shutdown | 0:48-0:49 |
| Scope | "Drizzle" on the oscilloscope trace before the trip | 0:49:04 |
| Outcome | Ran for a short time once cool, then shut down twice | 0:49:04-0:50:06 |

- No smoke, no explosion, no loss of regulation: the unit protected itself each time.
- Cybenetics requires 110% (825 W); TecLab says the unit does not hold it over time.

## Teardown and build quality

- Full EMI filter (2 X, 4 Y capacitors), fuse, varistor, thermistor and relay: "a good protection system".
- Primary: Teapo 85°C, "a good capacitor, not first line", which TecLab calls unsuitable for Brazil, "even more on the primary".
- Secondary: DC-DC and synchronous rectification; ChengX electrolytics, "not recommended for a Gold unit"; Capxon solid polymer, better than the ChengX.
- PCB: single-sided with jumper wires bridging traces, which the hosts call a cost cut that "makes no sense" since cheap units use double-sided boards.
- Martec fluid-dynamic fan: a cheaper brand with a better bearing type, a positive given the 5-year warranty.
- Arrhenius rule cited: every 10°C cooler roughly doubles capacitor life.

## Other topics covered

- 0:01-0:05: a Cooler Master GX III 850 tested earlier came in below its efficiency rating; Cooler Master asked for the unit back and sent two retail units from different places for a retest.
  Gamemax was sending its new GX line for testing.
- 0:05-0:07: TecLab tests one unit of one model and does not approve brands; makers have changed models after a test (Xigmatek in the past, the XPG Pylon recently, with fewer secondary capacitors).
- 0:09-0:12: native cables are cheaper to make and reach efficiency more easily than a modular panel; a simpler ATX version also cuts cost.
- 0:16-0:17: an Nvidia Americas delegation was to visit the lab the next day.
- 1:01-1:02: the 80 Plus test runs at 23 ±5°C; TecLab holds 25 ±1°C.
- 1:07:34: two GPUs (RX 6700 XT for games, GTX 1650 for streaming encode); PCIe traffic can be watched in AIDA64 or HWMonitor.
- 1:21-1:24: Pichau Nidus 500 W did well in an old TecLab test; Mancer 500 W was tested in the past.
- 1:24-1:26: no tests of TS Shara UPS units; HGTech surge protectors are good; a 2000 VA UPS runs a PC for about 10-15 minutes on its internal battery.
- 1:27-1:28: XPG Core Reactor units tested well and sold well after TecLab's test; the latest Pylon was weaker.
- 1:31-1:33: SuperFrame's own 1000 W and 850 W units tested well at TecLab; an EVGA 1000 P2 is an old Super Flower platform.
- 1:33-1:34: an XFX Pro 850 W semi-modular is a Seasonic platform.
- 1:39:30: a Super Flower 850 Gold without ATX 3.0 is fine for an RTX 4080; ATX 3.0 adds 160/180/200% excursion requirements.
- 1:43:30: Ronaldo guesses the same platform sold as 650 W would have passed, with lower temperature and ripple.
- 1:46-1:49: 50% load is the efficiency sweet spot; ATX 3.0 requires efficiency from 2% load.
- 1:51-1:52: Corsair RM units are usually good, the CV disappointed on ripple; judge 1000 W units (Thermaltake, Cooler Master, Cougar Polar) by model; Cougar belongs to HEC.

## Comparison with videos 93 and 99

- This is not the same test as video 93 (2024-09-12, Galax TecLab Edition 900W) or video 99 (2023-11-21, Kyber 850).
  It is the earlier Kyber 750W live that video 99 describes as background, two weeks before it.
- Same unit and revision as video 99's background: a 750 W Kyber bought by João Cavalete's crowdfunding that shut down repeatedly at 100% load on heat.
  Video 99 gives "about 149-150°C" for the hotspot; this video speaks 147, 150 and 152°C.
- Agreement on the 85°C primary: video 99 has XPG confirm the design always used an 85°C part and call the 105°C listing a typo; this video found Teapo 85°C and the Cybenetics report also says 85°C.
- Agreement on the PCB: video 99 says Cybenetics listed it dual layer and corrected it; this video found a single-sided board against a "double sided" Cybenetics entry.
- Disagreement with video 93, which says the Kyber TecLab tested was "possibly 750 W, made by Super Flower": this video names CWT as the OEM from the Cybenetics report, and treats SuperFrame as a separate brand from Super Flower.
- Video 99 says the 850 W box says ATX12V, not ATX 3.0; this video says the same for the 750 W box.
- Video 99's 850 W unit passed; this 750 W unit failed the 10-minute 100% step, so the two do not share a result.

## Creator's conclusions

- The unit did not hold its full rated load for 10-15 minutes, nor 110%; it shut down on over-temperature each time, without damage.
- Ronaldo calls the OTP "correctly adjusted" but says that does not excuse the failure.
- Efficiency started above 88% and fell as the unit heated.
- Criticisms: 85°C primary capacitor against a 105°C listing, ChengX secondary capacitors in a Gold unit, a single-sided PCB against a double-sided certification, no ATX 3.0.
- Positives: native 12VHPWR cable, good efficiency while cool, fluid-dynamic fan, 5-year warranty, low price.
- "Not a bomb", "not junk", but disappointing for an XPG; for buyers who never run 750 W full time it may still be worth it.
- Recommendations to XPG: a double-sided PCB, better secondary capacitors and a 105°C primary for hot countries.
- One unit of one batch; TecLab offered to test another unit.

## Relevance to the build

- Confirms the rejection in `analysis/psu.md` of the XPG Kyber 750: over-temperature trips at rated load (147-152°C hotspot at 750 W, 25.2°C ambient) and an 85°C Teapo bulk capacitor.
- Answers in part the open item on KYBER750G-BKCTW: the "Kyber SuperFrame" box and the TerabyteShop "Super Frame" listing carry the first Kyber (Teapo 85°C, CWT, ATX12V), the same internals as the Cybenetics Kyber 750 report.
  The part number itself is not spoken, and the video predates the Kyber II, so whether today's store stock is still this revision is left open.
- At the build's 300-450 W the unit would run at 40-60% load, below where it tripped; but the trip happened at 25°C ambient, and a 40°C room removes about 15°C of margin (inference).
- Its 60-68 mV of 12 V ripple at 750 W is above TecLab's 60 mV line and close to the MWE Gold 750 V3's 65.5 mV on Cybenetics (sheet 06; comparing two labs' numbers is inference).
- Not measured: hold-up time (the 13.7 ms in `analysis/psu.md` comes from sheet 06), 90 V input, 220 V input, noise, the overload ramp.
