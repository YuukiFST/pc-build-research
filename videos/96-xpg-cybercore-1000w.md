# 96 · XPG Cybercore 1000W Platinum (XPG & ADATA Brasil, TecLab review cut)

- **Channel:** XPG & ADATA Brasil (a cut of a TecLab live test, reposted by the brand)
- **Title:** Review Teclab - Cybercore 1000W Platinum...ou é Titanium?
- **URL:** https://www.youtube.com/watch?v=CkYsfsoeIY0
- **Date:** 2022-02-09
- **Duration:** 15:42
- **Format:** edited cut of a TecLab live stream; the description says the full video is on the TecLab channel.
- **Test starts at:** about 00:01:00, found in transcript (the load bench is set at 1000 W in the first two minutes).
- **Transcript:** `sources/transcripts/20220209_review-teclab-cybercore-1000w-platinum-ou-e-titani_CkYsfsoeIY0/`
- **Caption note:** auto-generated Portuguese captions, heavily mangled ("ponte" = fonte, "Whats" / "lotes" = watts, "rico" / "ripu" = ripple, "caitanya" = Titanium).
  Bench readings shown on screen and not spoken aloud are missing from the transcript.

## Unit under test

| Item | Value |
|---|---|
| Model | XPG Cybercore 1000W |
| Wattage | 1000 W |
| Rating on the box | 80 Plus Platinum |
| Sample origin | Sent by XPG to TecLab before any other reviewer in the world; not yet on sale in Brazil and the box could not be shown at the start |
| Other specs (OEM, topology, capacitors, fan, cables, warranty, price) | Not mentioned in this cut |

## Test setup

- TecLab load bench, operators named Jackson and Felipe.
- Input at 115 V, which the creator calls the most aggressive condition (said at 00:10:23).
- Load steps: 1000 W, 1100 W, 1200 W, then raised until shutdown.
- About 10 minutes at 1000 W before the first temperature reading.
- TecLab ripple cut lines stated: 60 mV on the 12 V rail; 35 mV on the minor rails (the captions are garbled here: "Olha aqui é 35 a linha de corte").
- Efficiency tolerance: TecLab accepts 0.2 percentage points below a tier threshold.
- Efficiency tiers as the creator explains them (115 V, full load): Bronze 82%, Gold 87%, Platinum 89%, Titanium 90%.

## Results

| Load | 12 V ripple | 5 V ripple | 5 VSB ripple | Worst 12 V reading | Efficiency | Power factor | Temperature | Notes |
|---|---|---|---|---|---|---|---|---|
| 1000 W (100%) | 24 mV, then 24.8-25 mV | 9.6 mV | 18 mV (captions: "a lista by 18") | 11.93 V | 90.16% (an earlier reading is cut by the captions: "90. 6007/11") | 99.9 (0.999) | 69°C after about 10 min ("did not reach 70°C"); a "24.7 graus" reading is also spoken, unclear what it measures | Above the Titanium threshold |
| 1100 W (110%) | 26.7-27.0 mV | not spoken | not spoken | 11.93 V | Titanium level (exact number not spoken) | 99.9 (0.999) | 68-69°C; "24.8" spoken again | Passed as Titanium |
| 1200 W (120%) | 29 mV (under 30 mV) | "ridiculous" (very low, number not spoken) | not spoken | 11.93 V | 89.9%, fluctuating 89.7-89.9% | not spoken | "94,54 graus" per the captions (number may be mangled) | Within Titanium with the 0.2-point tolerance |

### Overload / OPP

| Event | Load | Behaviour |
|---|---|---|
| Shutdown | 1203 W (repeated several times); one line says "desligou com 1.230" | Clean shutdown "like a Swiss watch", restarted at 1201 W and shut down again at the same point; ripple under 30 mV up to the trip |
| Reserve over rating | about 20% | No smoke, no failure |

- Hold-up, transient, crossload, 90 V and hot-box tests: not in this cut.

## Teardown and build quality

- Not opened in this cut; the creator says "we did not open it, but I suppose it has very good components to do this".

## Other topics covered

- 00:02:00-00:05:14: why efficiency tiers are easy to gain at the low end (White to Bronze to Gold, 82% to 87%) and hard at the top (Platinum to Titanium is about 1 point); most PSUs on the Brazilian market sit between Bronze and Gold, Silver and White are rare.
- 00:05:14: the creator guesses the unit is really a 1200 W design because it stays above 90% at 1000 W.
- 00:13:33: TecLab says it was likely also the first to test the earlier Core Reactor when it reached Brazil; praises XPG's work on cheaper models too.
- 00:13:33: a chat question about an XPG 650 W running an RTX 3050 gets "easily, yes" (captions garbled: "After 650 da conta da 3050 fácil dá sim").

## Creator's conclusions

- Approved: a Platinum-labelled 1000 W unit that measured Titanium efficiency at 1000 W and 1100 W, and Titanium within tolerance at 1200 W.
- Ripple under 30 mV up to 1200 W and a worst 12 V reading of 11.93 V, called "monstrous" stability.
- Precise overpower supervision: clean shutdown at about 1203 W.
- "XPG is to be congratulated, exemplary work."

## Relevance to the build

- Inference: 1000 W is far above what a 1080p/1440p build with a 140-310 W GPU and a Ryzen 5 7600-class CPU needs (roughly 300-450 W DC load).
  At that load this unit would run at 30-45% of its rating, but the price premium is hard to justify for this build.
- The test ran at TecLab's controlled room temperature, not a hot box; no 40°C or 50°C data in this cut.
- No price in R$ or warranty is given here; check the Brazilian market price before considering it.
- 2022 data: price and availability may have changed since.
