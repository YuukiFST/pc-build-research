# pc-build-research

A knowledge base for agents: every benchmark and finding from hardware reviewers' videos and sheets is recorded here, and an agent reads it all to put together the best gaming PC the evidence supports.

<!-- kb:sources -->
Built on 331 video notes and 15 sheet notes from hardware reviewers.
<!-- /kb:sources -->

<!-- kb:price-note -->
Prices are in BRL, paid upfront (PIX), read on 2026-11-23.
<!-- /kb:price-note -->
PC only, no monitor or peripherals. `—` means nothing worth buying fits.

## Pick a build

<!-- kb:matrix -->
| Use | Up to ~5,000 | Up to ~12,000 | Up to ~15,000 | Up to ~20,000 |
|---|---|---|---|---|
| 1080p | — | D | B | B |
| 1440p | — | D | B | B |
| 1440p high refresh | — | — | B | A |
| 4K | — | — | B | B |
| Esports and CPU-bound games | — | D | C | A |
<!-- /kb:matrix -->

Each cell is the fastest build for that use; a build may pass its column by a little.
Builds are lettered from the strongest (A) to the weakest (D).

## Builds

<!-- kb:builds -->
| | CPU | GPU | RAM | Motherboard | Total (BRL) |
|---|---|---|---|---|---|
| A | Ryzen 7 9800X3D | RX 9070 XT 16GB | 32GB DDR5-5200 | Gigabyte B850M Gaming X WiFi6E | 16,428.65 |
| B | Ryzen 5 7600X | RX 9070 XT 16GB | 32GB DDR5-5200 | Gigabyte B850M Gaming X WiFi6E | 15,328.65 |
| C | Ryzen 7 7800X3D | RX 9070 GRE 12GB | 32GB DDR5-5200 | Gigabyte B850M Gaming X WiFi6E | 14,458.65 |
| D | Ryzen 5 5500X3D | RX 9070 GRE 12GB | 32GB DDR4-3200 | MSI B550M Pro-VDH WiFi | 11,378.95 |
<!-- /kb:builds -->

<!-- kb:builds-rest -->
| | SSD | Cooler | Case | Power supply |
|---|---|---|---|---|
| A | Lexar NM790 1TB | Thermalright Phantom Spirit 120 SE | Montech Air 903 Max | Pichau Cluster 750W |
| B | Lexar NM790 1TB | Thermalright Phantom Spirit 120 SE | Montech Air 903 Max | Pichau Cluster 750W |
| C | Lexar NM790 1TB | Thermalright Phantom Spirit 120 SE | Montech Air 903 Max | Pichau Cluster 750W |
| D | Lexar NM790 512GB | Thermalright Phantom Spirit 120 SE | Montech X5 | Pichau Cluster 750W |
<!-- /kb:builds-rest -->

> **Building from scratch? Prefer AM5 (builds A, B, C).**
> AM4 is a dead end: no CPU upgrade, and DDR4 does not carry over.
> The creators recommend AM5 for a new build because of its upgrade path (videos 32, 33), and AM4 only to people who already own AM4 or DDR4 (videos 19, 22, 85, 153, 160); Hardware Unboxed says the 5500X3D makes "no sense for new builds" (video 270).
> Build D is on AM4 only because the platform costs R$ 1,779.70 less than AM5 with the same 32GB while DDR5 is dear, which makes it "a valid stopgap until RAM prices fall" (video 36). If the budget can stretch to build C or B, take AM5.

Check prices before buying. Build D also depends on one RX 9070 GRE model at 4,799.99.

## More

- [Builds in detail](analysis/builds.md): the rule behind the table, evidence and limits of each build, other CPU and GPU combinations.
- [Frame limiter, VRR and input latency](guides/frame-limiter-and-latency.md): how to set a cap, which limiter, Reflex and Anti-Lag, for Nvidia and Radeon.
- [Analysis](analysis/README.md): one file per part, with every decision and its sources.
- [Videos](videos/README.md) and [sheets](sheets/README.md): the evidence.
- Prices: [`data/prices.tsv`](data/prices.tsv).
