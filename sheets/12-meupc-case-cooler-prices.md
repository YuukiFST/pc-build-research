# 12 · meupc.net: Brazilian prices of the case and cooler finalists

- **Source:** meupc.net, a Brazilian price-comparison and PC-builder site (https://meupc.net/)
- **Read on:** 2026-11-19, through the user's Chrome (`browser-use`)
- **Method that worked:** the site's own quick-search box on the home page (`input.js-quicksearch`).
  Setting its value and firing an `input` event fills the result list (`.js-pecas-quicksearch`) with each product, its PIX price and its card price; the product pages (`/peca/<id>/<slug>`) give the specs and the store table.
  Typing with CDP `Input.insertText` alone left the list empty.
  The `/api/pesquisa-rapida?q=...` call used for sheet 02 was not used here (it answered "Método desconhecido" on this machine, per the user).
- **Affiliate disclosure:** the site may earn commissions from purchases through its store links ("Podemos receber comissões por compras feitas em lojas participantes").
- **Raw data:** `sources/sheets/20261119_meupc-case-cooler-prices/quick-search.tsv`, one row per search result (134 rows, 18 case and 12 cooler queries), with part numbers, both prices, status and URL
- Prices are PIX unless stated; "no store price" means the site knows the product but no store sells it on that day (sheet 02 convention).

## Case finalists (sheet 10)

| Case | Part number | PIX (R$) | Card (R$) | Status | CPU / GPU °C at 20°C, noise (sheet 10) |
|---|---|---|---|---|---|
| Montech XR | XRBK | 359.99 | 399.90 | priced (XR B also R$ 359.99; white XRWH R$ 399.99) | 62.2 / 78.5, 47.2 dBA |
| Montech X5 | X5BK | 399.99 | 444.40 | priced; other X5 and every X5M SKU without store price | 47.6 / 70.0, 51.7 dBA |
| Montech Air 903 Base | AIR 903 BASE (B) | 449.99 | 529.40 | priced; other SKUs without store price | 51.7 / 73.1, 46.5 dBA |
| **Montech Air 903 Max** | AIR 903 MAX (B) | **499.99** | 588.22 | priced; other SKUs without store price | 51.2 / 71.2, 45.6 dBA |
| Cooler Master MasterBox 600 | MB600-WGNN-S00 | 639.99 | 752.93 | priced; MB600-KGNN-S00 (ARG) R$ 884.72 | 48.1 / 70.1, 46.3 dBA |
| Lian Li Lancool 207 (reference) | LAN207RW, LAN207RX | — | — | no store price (last R$ 619.89 on 2026-10-25, sheet 02) | 49.1 / 70.6, 44.5 dBA |

**Other cases searched:**

| Case | PIX (R$) | Status |
|---|---|---|
| NZXT H5 Flow (2024, CC-H52FW-01 / CC-H52FB-01) | 499.99 / 629.99 | priced; TechPowerUp tested the RGB version (51.7 / 71.1°C) |
| Montech Sky Two GX Black | 599.99 | priced |
| Thermaltake Ceres 300 TG ARGB | 721.60-731.60 | priced (three colours) |
| Cooler Master MasterBox MB600L V2 | 309.71 | priced; not tested in sheet 10 |
| Lian Li Lancool 217 (LAN217INFW) | 999.99 | priced |
| be quiet! Pure Base 500FX | 1,250.83 | priced |
| NZXT H5 Flow RGB / Compact | 842.00-1,099.99 | priced |
| Fractal Design North Chalk | 1,599.99 | priced |
| Montech Sky Two, Lancool 216, Lancool 3, XPG Valor Air, Montech Sky One Lite, Phanteks XT Pro | — | no store price |
| Phanteks G37A, Lian Li Lancool 4 | — | not found |

## Cooler finalists (sheet 11)

| Cooler | Part number | PIX (R$) | Card (R$) | Status | Perf. 25 / 30 dBA (sheet 11) | Height |
|---|---|---|---|---|---|---|
| **Thermalright Phantom Spirit 120 SE** | PS120SE | **400.37** | 400.37 | priced (ARGB version without store price) | not tested | 154 mm (meupc.net spec) |
| ARCTIC Freezer 36 | ACFRE00123A (black, 159 mm) | 239.99 | 282.34 | priced; ACFRE00121A without store price; A-RGB R$ 235.28-289.99 | 99.00% / 98.95% (Freezer 36 Black) | 159 mm |
| Cooler Master Hyper 212 3DHP | MAY-T2HP-217PA-R1 (black, RGB LED) | 189.99 | 223.52 | priced | 97.85% (Black) or 94.24% (Black ARGB) / cannot reach 30 dBA | 158 mm |
| DeepCool AK400 | R-AK400-BKNNMN-G-1 | 172.75 | 172.75 | priced | not in the bench; A tier (sheet 08) | — |
| Thermalright Peerless Assassin 140 Black | — | — | — | not found | 102.49% / 103.50% | 158 mm |

- The meupc.net page for ACFRE00123A says "Freezer 36", black, 159 mm; Hardware Busters lists the "Freezer 36 Black" at 159 mm. The match rests on colour and height, since Hardware Busters gives no part number.
- The meupc.net Hyper 212 3DHP page names no "Black" or "ARGB" suffix and lists an RGB LED, so it is unclear which of the two tested versions it is.

**Other coolers searched:** Phantom Spirit 120 EVO R$ 551.32; Peerless Assassin 120 Black R$ 512.13 (other PA120 versions without store price); be quiet! Pure Rock 3 LX R$ 209.99 (the bench tests the Pure Rock 3, not the LX); DeepCool AK400 G2 Digital Nyx R$ 269.99; ARCTIC Liquid Freezer III Pro 360 R$ 631.34; Assassin X 120 Refined SE and Assassin Spirit 120 versions without store price; Cooler Master V4 Alpha 3DHP, FSP NP5 and FSP MP7 not found.

## Cost per performance (own calculation)

| Cooler | PIX (R$) | R$ per % at 25 dBA |
|---|---|---|
| Cooler Master Hyper 212 3DHP | 189.99 | 1.94 (Black) or 2.02 (Black ARGB) |
| ARCTIC Freezer 36 | 239.99 | 2.42 |
| Thermalright Phantom Spirit 120 SE | 400.37 | no bench result |

| Case | PIX (R$) | Extra over the Montech XR | CPU / GPU gain over the XR |
|---|---|---|---|
| Montech X5 | 399.99 | R$ 40.00 | -14.6°C / -8.5°C, +4.5 dBA |
| Montech Air 903 Base | 449.99 | R$ 90.00 | -10.5°C / -5.4°C, -0.7 dBA |
| Montech Air 903 Max | 499.99 | R$ 140.00 | -11.0°C / -7.3°C, -1.6 dBA |
| Cooler Master MasterBox 600 | 639.99 | R$ 280.00 | -14.1°C / -8.4°C, -0.9 dBA |

## Relevance to the build

- **Case:** the Montech XR is the cheapest finalist and the hottest; R$ 140 more buys the Air 903 Max, 11.0°C cooler on the CPU and 7.3°C on the GPU in TechPowerUp's gaming test and 1.6 dBA quieter (sheet 10).
  The X5 is cooler still for R$ 40 over the XR, but the loudest finalist (51.7 dBA).
- **Cooler:** the Phantom Spirit 120 SE costs R$ 160 more than the ARCTIC Freezer 36 and R$ 210 more than the Hyper 212 3DHP, both tested on Hardware Busters' bench; the Phantom Spirit has no bench result to price against.
- The Lancool 207 still has no store price; the Peerless Assassin 140 Black is not on meupc.net.
