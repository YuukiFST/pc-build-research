# 28 · Gamers Nexus: Arctic Liquid Freezer III 360 & 280 review

- **Channel:** Gamers Nexus
- **Title:** The New Best: Arctic Liquid Freezer III 360 & 280 CPU Cooler Review & Benchmarks
- **URL:** https://www.youtube.com/watch?v=zfffNRTOZCc
- **Date:** 2024-02-20
- **Transcript:** `sources/transcripts/20240220_the-new-best-arctic-liquid-freezer-iii-360-280-cpu_zfffNRTOZCc/`

## Test setup

- Main thermal test: 200 W load, noise-normalized across all coolers, reported as °C over ambient.
  The transcript does not name the CPU or the dBA target for the noise-normalized test.
- Second thermal test: 100% fan speed, with noise measured by GN's non-chamber method (the transcript says "test it at 20 in").
- Liquid Freezer III entries: pump at 70% with fans slightly faster, and pump at 100% with fans slightly slower, both to hit the same noise target. A third entry with the VRM fan off is only used for the VRM comparison.
  The transcript does not say which of the pump settings produced the headline number.
- AMD mounting now forces the offset bracket. Intel mounting forces Arctic's own LGA 1700 contact frame (no stock ILM option).
- VRM fan airflow: hot-wire anemometer at fixed points. Pump and VRM fan noise: hemi-anechoic chamber, mic about 10 inches from the pump, radiator fans off.
- Cold plate flatness: laser scanner (US$60,000, repeatability under 1 micron).
- No air coolers appear in this video.

## Prices (US$, US market, 2024-02-20)

| Model | Price |
|---|---|
| Liquid Freezer III 360 Black (main unit tested) | 130 |
| Liquid Freezer III 360 ARGB | 150 |
| Liquid Freezer III 280 Black | 120 |
| Liquid Freezer III 280 ARGB | 140 |
| Liquid Freezer III 420 Black | 140 |
| Liquid Freezer III 240 | Announced, no price given |
| Liquid Freezer II 420 (previous model, Amazon) | 92 |
| Liquid Freezer II 280 (previous model) | 82 |
| Thermalright LGA 1700 contact frame (aftermarket) | about 7 |

## Noise-normalized, 200 W (°C over ambient, lower is better)

| Cooler | °C over ambient | Note |
|---|---|---|
| Liquid Freezer III 360 | 46.7 | Chart leader. |
| DeepCool Mystique 360 | Within margin of error of the LF III 360 | Exact value not read out. |
| Liquid Freezer III 280 (ARGB) | About 50 | Lands with the Liquid Freezer II 420 without offset mount. |
| Liquid Freezer II 420 (offset bracket) | Behind the LF III 360 | Exact value not read out. |
| Lian Li Trinity (captions garble the full name) | Behind the LF III 360 and the Mystique | Exact value not read out. |

## 100% fan speed (°C over ambient and dBA)

| Cooler | °C over ambient | dBA | Note |
|---|---|---|---|
| Liquid Freezer III 360 | 45 | About 40 | Most coolers around it run at 50 dBA or more. |
| Lian Li Trinity (captions: "ga2 Trinity") | 1-2°C better than LF III 360 | 56 | |
| DeepCool Mystique 360 | 1-2°C better than LF III 360 | "Significantly louder" (value not read out) | |
| Liquid Freezer II 360 (no offset mount) | About 4°C worse than LF III 360 | Slightly louder than LF III 360 | Similar fan RPM. |
| Liquid Freezer III 280 | 46.6 | Not read out | About tied with the LF II 420. |
| Liquid Freezer II 280 (day-one, no offset) | 50.9 | Almost equal to the LF III 280 | |

GN reminder: every +10 dBA is perceived as roughly twice as loud, so a 55 dBA cooler sounds about twice as loud as the 40 dBA LF III 360 here.

## VRM fan

| Metric | Liquid Freezer III | Liquid Freezer II |
|---|---|---|
| VRM fan max speed | 2,500 RPM | Not given |
| Airflow, strongest points (top right, mid left) | 488 fpm and 425 fpm | Lower, spread more evenly (values not read out) |
| Airflow, other points | About 110-165 fpm | Not read out; weak spot top left (blocked by old mounting hardware) |
| VRM temperature reduction vs fan off, MOSFET 0 | 7°C | Smaller (value not read out) |
| VRM temperature reduction vs fan off, two other FETs | 6.3°C each | Smaller (value not read out) |

The bottom-left inductor gets less flow from the new fan.

## Pump and VRM fan noise (chamber, both at 100%)

| Metric | Result |
|---|---|
| LF III vs LF II perceived loudness | LF III "nearing two times louder" (dBA values not read out) |
| LF III frequency spike | Around 5,000 Hz |
| LF III louder bump vs LF II | Around 1,800 Hz |

GN notes it could not test how pump noise settles over weeks.

## LGA 1700 contact pressure and cold plate

| Item | Result |
|---|---|
| Intel stock ILM (with LF II 420) | Weak on the bottom edge, pressure in the wrong places. |
| Thermal Grizzly frame | Smooth, central contact, small gaps toward the I/O side. |
| Thermalright frame | First pass good with weak areas; a remount gave the best scan yet, but installation is less precise. |
| Arctic frame (LF III) | Better than the stock ILM, worse than Thermal Grizzly and Thermalright. Low pressure on the long sides and a weak channel about 8 mm in from the VRM-side edge, seen on two units (360 and 280). |
| Cold plate laser scan | Max point-to-point delta 60 microns. At 100x magnification a slight channel matches the weak pressure spot. |

## LGA 1700 thermals, 100% fan speed (°C over ambient)

The transcript does not give the CPU or power for this test. GN says it is not comparable to its older contact frame data.

| Cooler + mount | °C over ambient | dBA | Note |
|---|---|---|---|
| Arctic coolers on Intel stock ILM (two entries) | About 63 | Not read out | Worst on the chart. |
| DeepCool Mystique 360 + stock ILM | Top of the chart (value not read out) | 49 | Brute-forces past the ILM with noise. |
| Liquid Freezer II 420 + Thermalright frame | About 5°C better than ILM | Not read out | Within error of the Thermal Grizzly entry. |
| Liquid Freezer II 420 + Thermal Grizzly frame | About 5°C better than ILM | 45 (the 420 entry GN compares against) | |
| Liquid Freezer III 360 + Arctic frame | Between the two LF II 420 framed entries | 40 | About 5°C better than the original LF II 360 on the ILM. |

## Installation

- Intel: easy; foam pads on the frame touch the motherboard (like the Thermalright frame). Arctic gives no torque guidance; GN suggests snug.
- AMD: asymmetric left/right brackets for the forced offset. The leaf spring must be compressed while threading the screws, which GN calls tedious. Stiff tubing makes it harder.
- VRM fan attaches with magnets. The pump cap can be serviced without removing the cooler.

## Creator's conclusions

- Best noise-normalized cooler GN had tested at the time. At 100% fans the LF III 360 matched coolers about 10 dBA louder.
- Value "strongly competitive" at US$120-130 for the Black models, in a market of LCD coolers near US$200.
- Disappointments: the Arctic Intel contact frame (mandatory and worse than a US$7 Thermalright frame), and louder pump plus VRM fan at max speed.
- Arctic's support history (offset kit for LF II, proactive repair kits for the LF II gunk issue) counts in its favor.
- Verdict: "we can recommend the Liquid Freezer III".

## Relevance to the build

- The video has no air coolers, so it cannot compare the LF III with the Thermalright Phantom Spirit 120 SE directly.
  Video 05 (GN, 2025) puts the Liquid Freezer series about 1°C behind the Tryx Panorama 360, on a different test bench.
- Inference: °C over ambient adds to room temperature. At 200 W the LF III 360's 46.7°C delta becomes about 87°C in a 40°C room.
  A Ryzen 5 7500F/7600 draws far less than 200 W (general knowledge), so the 200 W gap between AIOs and air coolers overstates what this build needs.
- The forced AMD offset mount and good AM5 numbers make the LF III 280/360 the AIO to look at if one is ever needed. Check the price in Brazil first; US$120-130 (2024) is several times the price of a budget air cooler (general knowledge).
- Data is from February 2024 and the LGA 1700 results do not apply to AM5.
