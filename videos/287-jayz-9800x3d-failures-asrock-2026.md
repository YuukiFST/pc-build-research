# 287 · JayzTwoCents: more 9800X3D failures on ASRock boards in early 2026

- **Channel:** JayzTwoCents (Jay)
- **Title:** More 9800X3D are failing... but why?
- **URL:** https://www.youtube.com/watch?v=EiUtw4w3CQc
- **Date:** 2026-02-03 (21 min)
- **Transcript:** `sources/transcripts/20260203_more-9800x3d-are-failing-but-why_EiUtw4w3CQc/`
- **Captions:** auto-generated (`en-orig`, unedited). "9850 XD" is the Ryzen 7 9850X3D; "AESA" is AGESA; "Compyex" is Computex; "MicroEnter" is Micro Center.
  The price range for an 800-series board is cut by the captions ("at least two 3000 maybe $400"): only the US$400 upper figure is clear.

## Summary

- A commentary video, no lab test: Jay reports that 9800X3D failures resurfaced around the start of 2026, still mostly on ASRock boards.
- His own ASRock + 9800X3D system has run for more than a year without a problem, which he calls luck.

## History Jay gives

| Period | Event |
|---|---|
| End of 2024 | First Reddit post: a misinstalled CPU broke socket plastic, poor contact, burn (user error) |
| January-February 2025 onward | Real reports start; Gamers Nexus made "four" videos and found about three CPU batches over-represented (video 286) |
| 2025 | ASRock lab analysis pointed at PBO limits; BIOS updates 3.2, 3.25 and 3.4 adjusted voltages |
| Mid to late 2025 | Reports faded |
| Early 2026 (after the Ryzen 7 9850X3D launch) | Reports return; "five were reported in one day on Reddit" |
| Video date | ASRock BIOS at "3.8 or 3.9 or something like that" (Jay is not sure) |

## Failure data (Reddit-based, anecdotal per Jay)

| Measure | Figure |
|---|---|
| Community data set | 108 incidents linked to the 9800X3D; most were boot failures resolved with BIOS updates |
| Share on ASRock (current wave, AMD, PCMR and other subreddits) | almost 80% |
| Other vendors in the reports | Gigabyte, ASUS, MSI (no shares spoken) |
| Chipset: X870E | about 45% |
| Chipset: B850 | 33% |
| 800-series total | 77% (as spoken) |
| Chipset: B650 | 15% |
| Chipset: X670/X670E | 7% |
| Expected CPU failure rate | "in the low 1%s" (Jay's estimate) |
| His example of an alarming jump | 1.5% to 3%, double the rate |

- Jay reads the 800-series share as a sales effect, not a chipset cause: "chipset ... doesn't really seem to be the issue here".
- Symptom: a "00" POST code; some users then find scorch marks on the CPU pads.

## CPU families and boards named

- Failing CPU: Ryzen 7 9800X3D only.
- No Ryzen 7000 or non-X3D failure is named; Ryzen 7000 appears only as the CPUs 800-series boards remain compatible with.
- Boards: ASRock most represented; ASUS recently issued a note that it is aware of 9800X3D failures and advises the latest BIOS and AGESA.
- No board model is named.

## Causes discussed

| Cause | Jay's account |
|---|---|
| Socket debris or uneven socket plastic | keeps pads from contacting the highest-voltage pins, "about 1.8 volts because of the SOC" as Jay says, high resistance, scorching |
| PBO limits on ASRock | ASRock "allowing it to go just a bit too far", likened to ASUS and the Intel degradation case |
| Early boot failures | RAM sensitivity on the 9800X3D, RAM not on the QVL, boards shipped with a BIOS older than the CPU |
| Jay's own speculation | BIOS voltage-curve logic added for the 9850X3D (boost up to 5.6 GHz) may also apply to the 9800X3D; untested, would need logging both CPUs and a BIOS rollback |

## Prices (US$, video date)

| Item | Price |
|---|---|
| Ryzen 7 9800X3D | US$479 |
| Ryzen 7 9850X3D | US$500 |
| 800-series board for such a CPU | up to US$400 (lower bound cut by the captions) |

## Creator's advice

- Install the latest BIOS with its bundled AGESA from the board maker's site, not from AMD's site; boards can sit on shelves with an old BIOS.
  Most B650, B850 and X870 boards have BIOS Flashback, so a failed flash can be recovered.
- Inspect the AM5 socket and its plastic border for debris or thermal paste, and align the CPU correctly before closing the clamp.
- No PBO, no overclocking and no added voltage; only a negative Curve Optimizer is acceptable.
  Adding voltage on his 9850X3D did not help stability.
- Whether PBO or overclocking voids AMD's warranty is unclear; do not risk it.

## Relevance to the build

- Bears on `analysis/motherboard.md`: failures continued into February 2026 with almost 80% on ASRock, which supports the Gigabyte board for the X3D builds.
- Answers in part the open item "ASRock AM5 boards: the newest BIOS and whether CPU failures continue": they continue, but Jay does not know the current BIOS number and gives no failure rate per BIOS.
  Video 78 (2026-07-02) is newer than this one.
- Build B (ASRock B850M Pro-A, Ryzen 5 7600X): no non-X3D failure is named; the advice to keep PBO off and update the BIOS applies to any AM5 build (inference).
- At 40°C ambient the advice against PBO and added voltage costs little on a Ryzen 5 or X3D, which already run close to their limits (inference).
- Leaves open: the root cause, any measured failure rate, and a board-model breakdown (video 286 has one for 2025).
