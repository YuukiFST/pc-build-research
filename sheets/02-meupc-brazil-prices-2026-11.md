# 02 · meupc.net: Brazilian prices and availability for the build parts

- **Source:** meupc.net, a Brazilian price-comparison and PC-builder site (`https://meupc.net/build`)
- **Read on:** 2026-11-19, through the user's Chrome; the part lists load from an API that refuses requests outside a browser session
- **Method:** the site's quick search (`/api/pesquisa-rapida`) for each part in the build and its alternatives, plus the product pages of the GPUs, the board, the cases and the parts that were missing
- **Raw data:** `sources/sheets/20261119_meupc-prices/` (`quick-search.tsv`, `quick-search-extra.tsv`, `product-pages.tsv`), one row per search result, with the price, part numbers and URL

## Context

- meupc.net lists the lowest price it tracks across Brazilian stores (KaBuM!, Pichau, Terabyte, Amazon BR and others).
- Each item shows two prices: the **PIX** price (instant payment, usually the lowest) and the card price, often in installments, in parentheses.
  This note quotes the PIX price unless it says otherwise.
- "R$ —" means the site knows the product but no store sells it at that moment; this note calls that "no store price".
- **Affiliate disclosure:** the site states it may earn commissions from purchases through its store links ("Podemos receber comissões por compras feitas em lojas participantes"). It does not rate parts; it only lists prices.
- Prices change daily. These are a snapshot from one day, for comparing parts against each other, not a quote.

## Build parts: found, missing, replaced

| Part in the build | On meupc.net (2026-11-19) | PIX price (R$) | Card price (R$) | Status |
|---|---|---|---|---|
| Ryzen 5 7500F | not found | — | — | **missing** |
| Ryzen 5 7600 (box) | Processador AMD Ryzen 5 7600 (100-100001015BOX) | 999.99 | 1,176.40 | priced |
| Ryzen 5 9600X | 100-100001405WOF | 1,111.00 | 1,111.00 | priced |
| Thermalright Phantom Spirit 120 SE | PS120SE | 400.37 | 400.37 | priced |
| ASRock B850 Pro-A (ATX) | not found; only the **B850M Pro-A** (mATX) | 899.99 | 1,058.81 | **ATX missing** |
| ASRock B850M Pro RS | B850M PRO RS | 1,418.86 | 1,418.86 | priced |
| ASRock B850M Riptide WiFi | not found | — | — | **missing** |
| 32GB DDR5-6000 CL30 | Corsair Vengeance CMK32GX5M2B6000C30 | 5,499.99 | 6,470.58 | priced |
| 32GB DDR5-6000 CL30 | Kingston Fury Beast KF560C30BBEK2-32 | 6,459.99 | 7,599.90 | priced |
| 32GB DDR5 (value, added on the user's tip) | Corsair Vengeance CMK32GX5M2B5200C40, DDR5-5200 CL40 (40-40-40-77, 1.25 V) | 4,190.00 | 4,190.00 | priced; also R$ 4,194.57 and R$ 4,269.99 at other stores |
| WD SN850X 1TB | WDS100T2X0E | 2,498.99 | 2,939.90 | priced |
| Kingston KC3000 1TB | SKC3000S/1024G | 2,035.06 | 2,035.06 | priced |
| Lexar NM790 1TB | LNM790X001T-RNNNG | 1,299.99 | 1,529.40 | priced |
| Lian Li Lancool 207 | LAN207RW (white), LAN207RX (black) | — | — | **no store price**; last lowest R$ 619.89 PIX (R$ 688.70) on 2026-10-25 at KaBuM! |
| Pichau Cluster 750W | PG-CL750-BK01 | 445.99 | 524.69 | priced |

## GPUs

| GPU | Cheapest model | PIX price (R$) | Card price (R$) | Other models (PIX, R$) |
|---|---|---|---|---|
| Arc B580 12GB | ONIX Arc B580 OC (8346-00178) | 2,349.99 | 2,764.69 | ASRock Challenger 3,099.99; MAXSUN iCraft 3,260.86 |
| RX 9060 XT 8GB | XFX (RX-96TSW8GBQ) | 3,399.99 | 3,999.99 | Gigabyte Gaming OC 3,499.99 |
| RX 9060 XT 16GB | Sapphire Pulse, PowerColor Reaper, Asus Dual White | 3,999.99 | 4,705.87 | Asus Dual 4,099.99; ASRock Challenger, Asus Prime, XFX 4,199.99; PowerColor Hellhound 4,259.99 |
| RX 9070 GRE 12GB | Gigabyte Gaming OC (GV-R907GREGAMING OC-12GD) | 4,799.99 | 5,647.05 | PowerColor 6,494.10; Asus 6,680.00; XFX 9,260.24; Sapphire 9,634.18 |
| RX 9070 16GB | ASRock Challenger (RX9070 CL 16G) | 5,799.99 | 6,823.52 | XFX OC 5,899.99; Gigabyte Gaming OC, PowerColor 6,099.99 |
| RX 9070 XT 16GB | PowerColor Reaper; XFX Swift | 6,299.99 | 7,411.75 | PowerColor Hellhound 6,399.99; Gigabyte Gaming OC 6,691.89; ASRock Steel Legend 6,783.90; Asus Prime 6,799.99; Sapphire Pulse 6,899.99; XFX Mercury OC 7,099.99; XFX Mercury Magnetic Air 7,199.99; Asus TUF 7,399.99; Sapphire Nitro+ 7,699.99 |

- Only one RX 9070 GRE sits near R$ 5,000; every other GRE costs R$ 6,494 or more, above the cheapest RX 9070 XT.
- Model names come from the product page titles (e.g. "Speedster SWFT 319" for the XFX Swift, "Mercury OC Gaming").

**Price ratios (PIX, computed from the table):**

| Pair | Premium |
|---|---|
| RX 9060 XT 16GB over 8GB | +17.6% (R$ 600) |
| RX 9070 GRE over RX 9060 XT 16GB | +20.0% (R$ 800) |
| RX 9070 XT over RX 9070 | +8.6% (R$ 500) |
| RX 9070 XT over RX 9070 GRE | +31.3% (R$ 1,500) |
| RX 9060 XT 16GB over Arc B580 | +70.2% (R$ 1,650) |

## Replacements for missing parts

| Missing | Replacement on meupc.net | PIX price (R$) | Evidence |
|---|---|---|---|
| Ryzen 5 7500F | Ryzen 5 7600 | 999.99 | Same gaming performance; the 7600 is "a 7500F with integrated graphics and a stock cooler" (video 19) |
| ASRock B850 Pro-A (ATX) | ASRock B850M Pro-A (mATX) | 899.99 | "Same board as the Pro RS without the larger heatsinks", 8x 50A (video 14); the Pro RS held a Ryzen 9 9950X at 77°C with no power limit (video 14) |
| ASRock B850M Riptide WiFi | ASRock B850M Steel Legend WiFi | 1,748.90 | "White version of the Riptide", 12x 60A, Wi-Fi 7 (video 14) |
| (non-ASRock board for a Ryzen 9000 or X3D) | Gigabyte B850M Gaming X WiFi6E | 1,378.89 | 10x 60A, passed with no power limit (video 14); "next best mATX" (video 27) |
| Lian Li Lancool 207 | Montech XR (XRBK) | 359.99 | GN placed it behind the Lancool 207 among sub-US$100 cases, without numbers (video 92) |
| Lian Li Lancool 207 (best thermals) | Fractal Design North (Chalk, FD-C-NOR1C-01) | 1,599.99 | GN's best overall case of 2024; the North XL was within 1°C of the best CPU result (video 92) |

## Other parts searched

| Category | Product | PIX price (R$) | Card price (R$) | Note |
|---|---|---|---|---|
| CPU | Ryzen 5 7600X | 1,068.99 | 1,068.99 | |
| CPU | Ryzen 5 7600X3D | 1,489.99 | 1,752.93 | |
| CPU | Ryzen 7 5700X3D | 2,471.00 | 2,471.00 | AM4 |
| CPU | Ryzen 5 7500X3D, Ryzen 5 5600X3D | — | — | not found |
| Cooler | Thermalright Phantom Spirit 120 EVO | 551.32 | 551.32 | |
| Cooler | Thermalright Peerless Assassin 120 Black | 512.13 | 512.13 | other Peerless Assassin versions: no store price |
| Cooler | Deepcool AK400 | 172.75 | 172.75 | |
| Cooler | Thermalright Assassin Spirit V2 / 120 EVO, ID-Cooling SE-214-XT | — | — | no store price |
| Cooler | Thermalright Aqua Elite 240 V3 | 480.00 | 480.00 | AIO |
| Board | ASRock B850 LiveMixer WiFi | 2,213.79 | 2,213.79 | ATX |
| Board | Gigabyte B850 Eagle WiFi6E | 1,499.00 | 1,499.00 | ATX |
| Board | Gigabyte B850M Eagle WiFi6E ICE | 1,399.99 | 1,647.05 | |
| Board | ASRock B850M-X | 1,699.00 | 1,699.00 | priced above the B850M Pro RS |
| Board | ASRock B650M Pro RS | 1,034.90 | 1,034.90 | |
| Board | Asus B850M AYW Gaming WiFi | 1,149.99 | 1,352.93 | no VRM data in this repo |
| Board | MSI Pro B850M-A WiFi, ASRock B850 Riptide WiFi | — | — | not found |
| Board (AM4) | MSI B550M Pro-VDH WiFi | 920.75 | 920.75 | |
| Board (AM4) | MSI B550M Pro-VDH | 1,160.95 | 1,160.95 | |
| Board (AM4) | ASRock B550M Pro4 | 1,101.90 | 1,101.90 | |
| Board (AM4) | Pichau B550M Pro-VDH | 583.00 | 583.00 | Pichau's own board, not the MSI model |
| Memory | Corsair Vengeance 32GB DDR5-6000 CL36 (CMK32GX5M2E6000C36) | 4,655.00 | 4,655.00 | |
| Memory | G.Skill Trident Z5 Neo 32GB DDR5-6000 CL30-38 (F5-6000J3038F16GX2-TZ5NR) | 5,799.99 | 5,799.99 | |
| Memory | Corsair Vengeance 32GB DDR5-5200 CL40, gray (CMK32GX5M2B5200Z40) | 4,033.53 | 4,033.53 | single store |
| Memory | Corsair Vengeance 32GB DDR5-5200 CL40, white (CMK32GX5M2B5200C40W) | 4,359.87 | 4,359.87 | |
| Memory | Corsair Vengeance 32GB DDR5-5600 CL40 (CMK32GX5M2B5600C40) | 4,399.99 | 4,399.99 | |
| Memory | Corsair Vengeance 32GB DDR5-6000 CL38 (CMK32GX5M2B6000C38) | 4,916.68 | 4,916.68 | |
| Memory | Corsair Vengeance 32GB DDR5-6000 CL40 (CMK32GX5M2B6000C40) | 4,951.24 | 4,951.24 | |
| Memory | Corsair Vengeance 32GB DDR5-6000 CL28 (CMK32GX5M2B6000C28) | 5,199.99 | 5,777.70 | cheaper than the CL30 kit |
| Memory | Corsair Vengeance RGB 32GB DDR5-6200 CL36 (CMH32GX5M2B6200C36) | 4,699.99 | 5,529.30 | |
| Memory | Kingston Fury Beast 16GB DDR5-6000 CL30 kit (KF560C30BBEK2-16) | 5,354.50 | 5,354.50 | 2x 8GB, priced near the 32GB kits |
| Memory | Kingston Fury Beast 16GB DDR5-6000 CL30 single (KF560C30BBEA-16) | 2,749.99 | 3,235.28 | |
| Memory (AM4) | Corsair Vengeance LPX 32GB DDR4-3200 CL16 (CMK32GX4M2E3200C16) | 2,203.15 | 2,203.15 | |
| SSD 1TB | ADATA Legend 900 | 1,339.99 | 1,576.46 | |
| SSD 1TB | Lexar NM790 (LNM790X001T-RNNNU) | 1,899.00 | 1,899.00 | second NM790 1TB SKU |
| SSD 1TB | Samsung 990 Pro (MZ-V9P1T0BW) | 1,978.37 | 1,978.37 | |
| SSD 1TB | Kingston Fury Renegade (SFYR2S/1T0) | 2,324.68 | 2,324.68 | |
| SSD 1TB | WD SN7100 | 2,591.75 | 2,591.75 | |
| SSD 2TB | Kingston KC3000 | 2,999.99 | 3,529.40 | |
| SSD 2TB | ADATA Legend 900 | 3,349.00 | 3,349.00 | |
| SSD 2TB | WD SN850X (WDS200T2XHE) | 3,599.00 | 3,599.00 | |
| SSD 2TB | Lexar NM790 | — | — | no store price |
| Case | Montech X5 (X5BK) | 399.99 | 444.40 | no thermal test in this repo (video 89) |
| Case | Lian Li Lancool 217 (LAN217INFW) | 999.99 | 1,176.46 | no test in this repo |
| Case | Fractal North XL Chalk | 3,068.51 | 3,068.51 | |
| Case | Antec C8 / C8 ARGB, Antec Flux Pro (Noctua Edition only), Phanteks XT Pro / XT Pro Ultra, Lancool 216, Montech X5M | — | — | no store price |
| PSU | Gamemax GX700 | 379.99 | 447.05 | |
| PSU | Rise Mode Zeus 650W | 354.90 | 354.90 | |
| PSU | MSI MAG A850GL | 699.00 | 699.00 | |
| PSU | Gamemax GX750 | — | — | no store price |
| PSU | Duex Pulse 800W, Galax Omega 850W, Super Flower Leadex III Gold 650, Gamdias Cyclops 750B | — | — | not found (meupc.net lists the Duex Pulse **Pro** line, which no video here tests) |

## Platform cost: AM5 vs AM4 (CPU + board + 32GB RAM, PIX)

| Platform | Parts | Total (R$) |
|---|---|---|
| AM5, CL30 | Ryzen 5 7600 999.99 + ASRock B850M Pro-A 899.99 + Corsair DDR5-6000 CL30 5,499.99 | **7,399.97** |
| AM5, CL36 | same with Corsair DDR5-6000 CL36 4,655.00 | **6,554.98** |
| AM5, DDR5-5200 | same with Corsair DDR5-5200 CL40 4,190.00 | **6,089.98** |
| AM4 | Ryzen 7 5700X3D 2,471.00 + MSI B550M Pro-VDH WiFi 920.75 + Corsair DDR4-3200 CL16 2,203.15 | **5,594.90** |

- AM4 is R$ 495.08 cheaper than AM5 with the DDR5-5200 kit, R$ 960.08 with DDR5-6000 CL36 and R$ 1,805.07 with CL30.
- Memory is now the most expensive part of the AM5 platform: the 32GB DDR5 kit costs more than five times the Ryzen 5 7600.

## Relevance to the build

- First Brazilian prices for the build. They close part of the "Brazilian prices" open item for one date.
- **Missing parts were replaced with equivalents that are on the site and backed by the same videos:** 7600 for the 7500F, B850M Pro-A for the B850 Pro-A, B850M Steel Legend WiFi for the B850M Riptide WiFi, and Montech XR or Fractal North for the Lancool 207.
- **GPU decision rules applied to these prices:**
  - The RX 9070 XT costs 8.6% more than the RX 9070, below the 15% line of video 82, so the XT replaces the 9070 for 1440p high refresh.
  - The RX 9060 XT 8GB saves only R$ 600 over the 16GB, so the 8GB card has no place in the build (videos 57, 65).
  - The RX 9070 GRE makes sense only in the Gigabyte Gaming OC at R$ 4,799.99; the other GRE models cost more than an RX 9070 XT.
- **Ryzen 5 9600X:** R$ 111.01 (11.1%) over the 7600, inside the 9600X rule of video 19 (about US$20 more on a US$150 CPU). But the 9600X is Ryzen 9000, the family named in the ASRock CPU death reports (video 78), so it pairs with the Gigabyte B850M Gaming X WiFi6E, not with an ASRock board.
- **AM4 vs AM5:** with near-equal gaming performance (videos 31, 33), the gap is R$ 495-1,805 depending on the DDR5 kit; see the analysis for the trade-off.
- **Bias:** meupc.net earns commissions on purchases through its links, and the listed price is the best price at one moment; check stock and seller before buying.
