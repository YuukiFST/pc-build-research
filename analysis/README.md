# Analysis

How the evidence in this repo becomes a build.
Start here for any question about a part or a build.

## Layers

Each layer is derived from the one above it and cites it, so a claim can be walked back to a source.

| Layer | Where | Holds | Changes when |
|---|---|---|---|
| Sources | `sources/transcripts/`, `sources/sheets/` | Transcripts and captured tables, as read | A source is added; never edited |
| Notes | `videos/NN-*.md`, `sheets/NN-*.md` | Every number one source presents | A source is added |
| Analysis | `analysis/<part>.md` | One decision per part: pick, alternatives, rejected, the evidence, where sources disagree | A note confirms, changes or contradicts it |
| Prices | `data/prices.tsv` | One current Brazilian price per part, with date, sheet and URL | Prices are refreshed |
| Builds | `data/builds.json`, rendered into [builds.md](builds.md) and the root README | The parts of each build and the use-by-budget matrix | A decision or a price changes |

`python scripts/kb.py render` rewrites the build tables and the "Cited in" column of both note indexes.
`python scripts/kb.py check` fails when a note is cited by no analysis file, a citation points to no note, a build names an unpriced part, a table is stale, a link is broken or an analysis file passes 500 lines.

## Which file answers what

| Question | File |
|---|---|
| Which build for a use and a budget, and what it cannot do | [builds.md](builds.md) |
| Which CPU, and why the Ryzen 5 5600 class is out | [cpu.md](cpu.md) |
| Does this game need a faster CPU or a faster GPU; esports; which X3D | [cpu-or-gpu-bound.md](cpu-or-gpu-bound.md) |
| Which GPU and which model of it | [gpu.md](gpu.md) |
| What 2026 releases demand: FPS per card, VRAM, CPU limits | [games-2026.md](games-2026.md) |
| Arc B580 | [gpu-arc-b580.md](gpu-arc-b580.md) |
| Memory capacity and speed | [memory.md](memory.md) |
| Motherboard, VRM, the ASRock failures | [motherboard.md](motherboard.md) |
| CPU cooler | [cooler.md](cooler.md) |
| Case and airflow | [case.md](case.md) |
| Power supply | [psu.md](psu.md) |
| SSD | [storage.md](storage.md) |
| Frame limiters, VRR, reading 1% lows, monitor candidates | [display-and-settings.md](display-and-settings.md) |
| What is still unmeasured | [open-items.md](open-items.md) |

Every part file opens with a **Decision** section (pick, alternatives, rejected, 40°C notes) and keeps the evidence below it.
To find every note behind a part, read its citations; to find where a note is used, read the "Cited in" column of [`../videos/README.md`](../videos/README.md) or [`../sheets/README.md`](../sheets/README.md).

## Answering a build question

1. Read [builds.md](builds.md): the floors, the matrix and each build's limits.
2. Read the Decision section of each part file the question touches.
3. Check the dates in `data/prices.tsv`; refresh the prices the answer depends on when they are over a month old.
4. For a use, budget or part the builds do not cover, apply the same rule: floors first, then the fastest evidence-backed option that fits, with every claim cited.
5. What no note measures is an inference: say so, and add it to [open-items.md](open-items.md).

## Sources that feed no decision

- Nvidia Reflex Latency Analyzer, a G-Sync-module monitor feature: averages 20 clicks and missed a 1,000 to 125 Hz polling change that LDAT caught (video 331). Not usable with a Radeon or FreeSync screen.
- RTX Spark laptop: poor for gaming, US$3,499 with performance near a desktop RTX 5060 (video 06).
- Used GTX 1080 Ti: about RTX 4060 / RX 6600 XT performance with no RT hardware, at about 280 W; US$150-200 used in the US in April 2024 (video 50). Not a pick: it is less efficient than the RDNA 4 cards in a 40°C room, and Brazilian used prices are unchecked.
- The PC Builder channel publishes recommendations without benchmarks; its notes were removed at the user's request (AGENTS.md, Evidence rules).
