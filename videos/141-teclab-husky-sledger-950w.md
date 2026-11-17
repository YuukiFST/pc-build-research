# 141 · Husky Sledger 950W transient test (TecLab short)

- **Channel:** TecLab
- **Title:** TESTE SINISTRO! FONTE HUSKY
- **URL:** https://www.youtube.com/watch?v=V5R0t4Ov4JM
- **Date:** 2025-09-15
- **Duration:** 2:58
- **Format:** short
- **Test starts at:** the whole video is the test (found in transcript).
- **Transcript:** `sources/transcripts/20250915_teste-sinistro-fonte-husky_V5R0t4Ov4JM/`
- **Caption note:** Portuguese captions (`pt`). "Husk Sledger" = Husky Sledger; "Power Scurgion" is a mangled instrument name. The description is empty.

The short answers a viewer's question about the power reading in an earlier "teste do terror" (overload torture test) video.

## Unit under test

| Spec | Value |
|---|---|
| Brand / model | Husky Sledger |
| Wattage | 950 W |
| Other Husky units tested by TecLab | 850 W and 950 W, "went very well" |
| Where sold | Believed exclusive to KaBuM; TecLab does not know whether the brand belongs to KaBuM |

No other spec is spoken here.
See note 142 for the 950 W efficiency/ripple readings.

## Test setup

- Electronic load bench plus an oscilloscope with a current probe; the oscilloscope samples much faster, so it catches short peaks the load's display averages away.
- Transient-load demo: an RTX 5090 (lent by Gigabyte) running Cyberpunk, with the current read from the magnetic field around the cable.

## Results

| Measurement | Value |
|---|---|
| Overload profile | 200% load, repeated uninterrupted overload pulses ("tempos de 01" in the captions) |
| Power read on the oscilloscope | 1940 W (a viewer had read 1090 W on the load display) |
| Average current | 79 A |
| Peak current | 160 A (spoken), 163 A (on the graph) |
| Peak duration | about 0.1 ms |

| Transient demo (RTX 5090, Cyberpunk) | Value |
|---|---|
| Average consumption | about 510 W |
| Transient peak recorded | 1200 W |

The unit survived the 200% overload pulses; the short does not report a failure.

## Teardown and build quality

Not shown; the creator says the inside will be shown in a later video.

## Other topics covered

- Why a good oscilloscope matters: microsecond peaks are invisible to the load bench's display.
- A GPU averaging 510 W can pull 1200 W peaks for an instant, which the creator raises against "those specialists" who size PSUs only by average power.
- TecLab will test other Husky models if the brand sends them.

## Creator's conclusions

The Husky Sledger 950 W "is really good": it handled 200% overload pulses with 163 A peaks.

## Relevance to the build

The transient demo supports leaving headroom over average GPU power: a 140-310 W GPU can spike well above its rating for fractions of a millisecond (inference from the RTX 5090 demo, which is a far bigger card).
A 950 W unit is oversized for a 1080p/1440p build; the result matters as a sign of the Husky line's quality (inference).

## Pending

- Price, rating and specs of the Sledger 950 W are not spoken here.
- The overload timing ("tempos de 01") is cut by the auto-captions.
