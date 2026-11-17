# 87 · JayzTwoCents: how to optimize case airflow

- **Channel:** JayzTwoCents (Jay)
- **Title:** How to optimize your case airflow!
- **URL:** https://www.youtube.com/watch?v=Ba6w3QdnWBw
- **Date:** 2023-02-05 (15 min). Old video; the principles do not depend on current parts.
- **Transcript:** `sources/transcripts/20230205_how-to-optimize-your-case-airflow_Ba6w3QdnWBw/`
- **Captions:** auto-generated (`en-orig`).

## Test setup

- No measurements. Jay explains positive, negative and neutral case pressure on a case with the side panel removed, then shows how to check pressure with a stick of incense.
- No temperatures, RPM, CFM or noise figures are given.
- The case is not named in the narration. It fits two 120 mm or two 140 mm fans on top and one 120 mm at the rear, with a mesh front.

## Numbers spoken

| Item | Value | Context |
|---|---|---|
| Cheap Antec fans (earlier video) | 5 fans for US$20 | Jay's advice: fill as many fan slots as possible |
| Ambient vs component temperature | 1:1 | 1°C more air inside the case raises component temperature by 1°C |
| Example layout | 2x 140 mm top + 1x 120 mm rear | Used to show how fan size and count can tip a case to negative pressure |
| Last time he covered the topic | 2014 or 2015 | As spoken |

## Concepts

| Pressure | Definition | Effect |
|---|---|---|
| Positive | Intake moves more air (CFM) than exhaust | Air leaves through every gap; less dust. Jay's preference: "slightly positive is best" |
| Neutral | Intake equals exhaust | "Ideal"; fans direct the air where intended |
| Negative | Exhaust moves more than intake | Air is pulled in through unfiltered gaps: more dust, and possibly higher temperatures; an exhaust fan beside an open vent can recirculate air that never touches the components |

## Creator's rules

- Any fan layout beats no fans: inefficient air movement is still better than none.
- More fans at lower RPM give the same air exchange as fewer fans at high RPM, with less noise.
- **"RPM is king":** balance the case with fan speed, not fan count.
  - Intake fans face the most resistance (mesh, dust filters, glass fronts with side gaps), so run them faster than the exhaust fans.
  - 140 mm fans move more air per RPM than 120 mm fans but have less static pressure.
- Tuning procedure:
  1. Set intake fan curves first, as fast as the noise allows under load.
  2. Close the case and hold burning incense next to vents with no fan.
  3. Smoke pulled in means negative pressure: raise intake RPM or lower exhaust RPM.
  4. Smoke blown out hard means strong positive pressure: lower intake RPM until it is only slightly pushed out.
- With the system off, the bottom-facing PSU fan pulls air through the bottom, so test with the system running.
- Bottom-intake cases (Lian Li O11 Dynamic style) follow the same rules with an upward airflow.
- Fine micromesh and solid glass fronts with small gaps slow intake; mesh hole size matters.

## Relevance to the build

- **40°C ambient:** the 1:1 rule means the case cannot cool below room temperature. Every degree the case air rises above the room is added to CPU and GPU temperatures, so fast air exchange matters more in a hot room (inference built on the creator's 1:1 rule).
- Supports the analysis' "mesh front, 3+ fans": run intake faster than exhaust for slightly positive pressure, which also keeps dust out (more relevant with a window open in a hot city, inference).
- Incense test is a free check after the build.
- No case or fan pick comes from this video.
