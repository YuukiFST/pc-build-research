# 11 · New budget B650 boards: mostly bad (April 2024)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** New AMD B650 Boards: Mostly CRAP! Budget B650 Roundup 2024
- **URL:** https://www.youtube.com/watch?v=naX-DnKekCM
- **Date:** 2024-04-13
- **Transcript:** `sources/transcripts/20240413_new-amd-b650-boards-mostly-crap-budget-b650-roundu_naX-DnKekCM/`

## Test setup

- Hyte Y70 Touch case, Arctic Liquid Freezer III 360 AIO.
- CPU: Ryzen 9 7950X running Cinebench 2024 in a loop for 1 hour. Peak PCB temperature with K-type thermocouples, ambient held at 21°C.
- New AGESA BIOS: results are not comparable with the 2023 video.
- Pass reference: ASRock B650M HDV/M.2 (US$120): 84°C, over 5.1 GHz at 200 W, about 2,100 points in 10 min (the auto-captions cut the number: "2,1 4"), only 5% below the best possible result.

## Results

| Board | Price (US$) | Vcore VRM | Result after 1 h of load |
|---|---|---|---|
| ASRock B650M HDV/M.2 | 120 | 8x 50A power stages | 84°C, pass |
| Gigabyte B650M DS3H | 150 | — | Excellent, flagship-level performance |
| MSI Pro B650M-A WiFi | 150 | 8x 55A | Pass |
| **ASRock B650M Pro RS** | 135 | 8x 50A | **Pass**, under 90°C, could not sustain the full 200 W |
| ASRock B650M PG Lightning (mATX) | about 100 (estimate) | 6x 50A | Borderline: 95°C, about 2% lower clock. The power limit is quoted as 165 W and later as 155 W in the same narration. |
| MSI Pro B650M-P | 120 | 6 phases, discrete MOSFETs | Fail: 135 W limit, over 90°C, 4,620 MHz, 1,918 pts |
| MSI Pro B650M-B | 135 | 6 discrete phases, no heatsink | Fail: 90 W limit, 3,980 MHz, 1,718 pts |
| Gigabyte B650M Gaming WiFi | about 140 (estimate) | 5 discrete phases | Fail: drops to 100 W, 3,415 MHz, 1,384 pts. The DS3H is almost 60% faster. |
| Gigabyte B650M D3HP | 120 | 5 discrete phases | Fail: 146 W, 3,570 MHz, 1,411 pts |
| ASRock B650M-H/M.2+ | 100 | 6x 50A, cheaper components | Fail: 122 W average, 3,050 MHz, 1,473 pts |
| Asus Prime B650-Plus | — | Discrete | Fail: 112°C, 4,840 MHz, 1,849 pts |
| Gigabyte B650M K | 125 | 4 doubled phases | Fail: 4,320 MHz, 186 W |
| Gigabyte B650M C V2 | — | 5 phases | **Worst B650**: about 3 GHz, 1,120 pts |

## Creator's conclusions

- On these bad boards a 7950X runs over 20% slower than on the HDV.
- Short tests mislead: on a single pass the B650M K was 28% faster because it had not heated up yet.
- Vendors advertise 170 W Ryzen 9 support on boards that cannot sustain it.
- Ryzen 5 and Ryzen 7 likely work on the bad boards, but they cost the same or more than good ones and remove the upgrade path.

## Relevance to the build

- Even with a Ryzen 5 7600, buying a board that sustains a Ryzen 9 keeps the AM5 upgrade path open.
