# Case and airflow

The case picks and the airflow rules.
Prices are the 2026-11-23 ones in `data/prices.tsv` (sheet 15) unless a line says otherwise.

## Decision

| Role | Pick (R$) | Why |
|---|---|---|
| Builds B, C, D, E | Montech Air 903 Max (519.99) | 51.2°C CPU and 71.2°C GPU at 45.6 dBA in TechPowerUp's gaming test, within 2.1°C and 0.6°C of the Lancool 207; 180 mm cooler and 400 mm GPU clearance (sheets 10, 12) |
| Build A | Montech X5 (399.99) | The coolest finalist, 47.6°C and 70.0°C, and the loudest, 51.7 dBA on its own fan curve; 165 mm cooler limit (sheets 10, 12) |

- **For a 40°C room with R$ 120 more:** Cooler Master MasterBox 600 (639.99 on 2026-11-19, sheet 12), 3.1°C and 1.1°C cooler than the Air 903 Max at 0.7 dBA more (sheet 10).
- **Best tested, not sold:** Lian Li Lancool 207 (video 92, sheet 10); buy it if it returns near its last price, R$ 619.89.
- **Rejected:** Montech XR, 62.2°C and 78.5°C, 11.0°C and 7.3°C hotter than the Air 903 Max (sheet 10).
- **What the ranking lacks:** TechPowerUp cools the CPU with an AIO and runs each case on its own fan curve (sheet 10), so the order with an air tower at equal noise is unproven. GN tests at a fixed 27 dBA with an air cooler, but none of the finalists sold in Brazil is in its charts (videos 266, 267).

- **Best tested: Lian Li Lancool 207**, the pick wherever it is sold (US$80, 2x140 front and 2x120 bottom intake under the GPU). At full fan speed it ties the Antec Flux Pro: CPU 38°C / P-cores 42°C, GPU 38.2°C, GPU memory 41°C over ambient, VRM 21°C and RAM 17°C, the best GN has measured. At equal noise (27 dBA at 1 m) the Flux Pro wins; the 207 reads CPU 41 / 45°C there (video 92).
  Weak points: the tool-less side panel closes only with tidy cables, and the PSU has little clearance above the desk (video 92).
  The review itself (video 267) gives, at 27 dBA: CPU 41°C all-core and 44°C on the P-cores, GPU 42°C, GPU memory 47°C and hotspot 55°C over ambient. At stock full speed (41.6 dBA) it reads 41.6°C on the P-cores and 38°C on the GPU, with DDR5 at 21°C and VRM at 27°C, and it gives 38 / 42°C as the result with standardized Noctua fans. The two notes disagree on which configuration the 38 / 42°C belongs to, and on 44 against 45°C; both are recorded.
  GN keeps it as the best case under US$100 in 2025 and puts it "significantly ahead" of the Montech XR in noise-normalized CPU thermals (video 266). Hardware Canucks finds it only at US$89.99 and up, with the best panel steel of three budget cases, and speaks no temperatures (video 269). GN advises a power supply of 150 mm or less in it (video 267).
- **Brazil, 2026-11-19 (sheet 02):** the Lancool 207 has no store price on meupc.net (last lowest R$ 619.89 PIX at KaBuM! on 2026-10-25); the Antec C8, Flux Pro and Phanteks XT Pro have none either.
  Available: **Montech XR** (R$ 359.99), which GN placed behind the 207 among sub-US$100 cases without numbers (video 92); Fractal Design North (R$ 1,599.99), GN's best overall (video 92); the Lancool 217 (R$ 999.99) has no thermal test here; the Montech X5 (R$ 399.99) is tested below.
  Superseded on 2026-11-19 by the TechPowerUp data below: the Montech XR is no longer the pick.
- **TechPowerUp case bench (sheet 10, gaming test, i5-12600K + RTX 4080/4070, normalized to a 20°C room):** Montech XR 62.2°C CPU / 78.5°C GPU / 47.2 dBA; Lancool 207 49.1 / 70.6 / 44.5; Montech Air 903 Max 51.2 / 71.2 / 45.6; Air 903 Base 51.7 / 73.1 / 46.5; Montech X5 47.6 / 70.0 / 51.7; Cooler Master MasterBox 600 48.1 / 70.1 / 46.3.
  This closes "Montech XR thermals": it sits in the bottom third of TechPowerUp's chart, 13.1°C (CPU) and 7.9°C (GPU) behind the Lancool 207, which agrees with GN placing it behind the 207 (video 92).
  The X5 is the coolest finalist but the loudest at 51.7 dBA under its own fan curve; the Air 903 Max is within 1.5°C / 0.6°C of the 207 at 1.1 dBA more.
  In a 40°C room these become about 82°C CPU and 98°C GPU probe readings in the XR vs about 71°C and 91°C in the Air 903 Max (inference: +20°C on TechPowerUp's 20°C baseline, video 87).
- **Decision (2026-11-19): Montech Air 903 Max, R$ 499.99 PIX (sheet 12).** R$ 140 over the XR buys 11.0°C (CPU) and 7.3°C (GPU) less and 1.6 dBA less noise; it takes a 180 mm cooler, a 400 mm GPU and mATX boards (sheet 10).
  The Montech X5 (R$ 399.99) runs 3.6°C / 1.2°C cooler than the Air 903 Max but 6.1 dBA louder on its own curve; with noise a stated priority, the Air 903 Max wins (inference: no equal-noise test exists).
  The MasterBox 600 (R$ 639.99) is 3.1°C / 1.1°C cooler for R$ 140 more and 0.7 dBA louder. The Lancool 207 (49.1 / 70.6°C, 44.5 dBA) stays the best tested case but has no store price.
- **Montech Air 903 Base against Max (video 268):** the CPU reads 72°C in both and the GPU 1°C apart, with the Max 2 dB louder for its fourth fan (stock fans at 1,600 RPM, ambient not stated); sheet 10 has the Max 0.5°C and 1.9°C cooler. The Base cost US$65 against US$79 (August 2023); it has no Brazilian price here.
- **GN's 2025 winners (video 266):** Fractal Meshify 3 best overall (US$130-144) and best noise-normalized CPU at 44°C over ambient at 27 dBA, Lancool 217 best noise-normalized VRM and RAM, Antec Flux Pro best noise-normalized GPU, Corsair Frame 4000D RS ARGB best mid-range. None of the Montech X5, Air 903 Max or MasterBox 600 is in GN's charts.
- Antec C8 ARGB (US$150; about US$100 without fans): excellent GPU, weak CPU in its stock layout. Fractal North / North XL: best overall, price cut by the captions. Avoid the Corsair 6500D/6500X (US$200, later about US$150), worse than the C8 (video 92).
- 2025 previews without thermal tests: Montech X5 ATX (US$70-75, 3x140 + 1x120), Montech X5M mATX (US$60, 4x120), Phanteks G37A (US$60, 3x120), Lian Li Lancool 4 (US$130, 6 fans), Thermalright TRM10 and Lian Li Vector 100 Mini (US$45, no fans); pre-tariff target prices (video 89). GN says a new case at US$60 or less loses to a used one (video 92).
- **Airflow rules:** mesh front plus bottom intake over a ventilated shroud wins GN's tests (video 92). Aim for neutral to slightly positive pressure, with intake fans spinning faster than exhaust; check with incense smoke at the panel gaps (video 87).
- **40°C ambient:** case air temperature passes to the parts 1:1 (video 87). GN's deltas plus 40°C give about 78°C CPU and GPU at full fan speed and about 81°C CPU at 27 dBA, at a test load the note does not state (inference).
