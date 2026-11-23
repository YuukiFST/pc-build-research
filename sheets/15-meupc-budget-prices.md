# 15 · meupc.net: prices for the budget matrix

- **Source:** meupc.net, a Brazilian price-comparison site (https://meupc.net/)
- **Read on:** 2026-11-23, plain HTTP on the public product pages listed in the site's `sitemap.xml` (`robots.txt` allows them); no API and no browser.
- **Affiliate disclosure:** the site may earn commissions from purchases through its store links.
- **Raw data:** `sources/sheets/20261123_meupc-budget-prices/product-pages.tsv`, 427 pages, 287 with a store price: lowest PIX price, every store's PIX price, URL. An empty price means no store sells it.
- **Scope:** the parts of sheets 02 and 12 that had a price, plus candidate CPUs, B550 boards, DDR4 and 16GB kits, SSDs and GPUs. It is not the full catalogue. The RTX 5060, 5060 Ti and 5070 pages were not searched; video 23 lists them to avoid.

## Prices used in the matrix

| Part | PIX R$ 2026-11-23 | 2026-11-19 (sheets 02, 12) |
|---|---|---|
| Ryzen 5 5600 | 829.99 | not compared |
| Ryzen 5 7600 / 7600X | 1,159.99 / **1,049.99** | 999.99 / 1,068.99 |
| Ryzen 5 9600X | 1,199.99 | 1,111.00 |
| Ryzen 7 5800X3D / 7800X3D / 9800X3D | 1,899.99 / 1,679.99 / 2,149.99 | same as sheet 13 |
| Ryzen 5 5500X3D / 7600X3D | 1,476.00 / 1,599.99 | — / 1,489.99 |
| Core Ultra 5 225F / Ryzen 5 8400F / Ryzen 5 5500 | 499.99 / 759.99 / 499.99 | not compared |
| Hyper 212 3DHP / Phantom Spirit 120 SE | 169.99 / 404.94 | 189.99 / 400.37 |
| MSI B550M Pro-VDH WiFi / ASRock B850M Pro-A / Gigabyte B850M Gaming X WiFi6E | 848.90 / 969.99 / 1,378.89 | 920.75 / 899.99 / 1,378.89 |
| DDR4-3200 16GB 2x8 (KF432C16BBK2/16) / 32GB 2x16 (CMK32GX4M2E3200C16) | 1,099.99 / 2,203.15 | — / 2,203.15 |
| DDR5 32GB 2x16: 5200 CL40 (CMK32GX5M2B5200Z40) / 6000 CL36 / 6000 CL30 | 3,878.87 / 4,589.00 / 5,699.00 | 4,190.00 / 4,655.00 / 5,499.99 |
| DDR5-5200 16GB 2x8 (CMK16GX5M2B5200Z40) | 2,499.99 | — |
| Lexar NM790 512GB / 1TB | 799.99 / 1,349.99 | — / 1,299.99 |
| Montech X5 / Air 903 Max | 399.99 / 519.99 | 399.99 / 499.99 |
| MWE Gold 750 V3 / Pichau Cluster 750W | 369.99 / 445.99 | 369.99 / 445.99 |
| Arc B570 / B580 | 2,299.99 / 2,349.99 | — / 2,349.99 |
| RX 9060 XT 8GB / 16GB | 3,499.99 / 3,999.99 | 3,399.99 / 3,999.99 |
| RX 9070 GRE / 9070 / 9070 XT | 4,799.99 / 5,799.99 / 6,299.99 | same |
| RTX 5070 Ti / RTX 5080 | 9,299.99 / 14,999.99 | not compared |

- The GRE at R$ 4,799.99 is still one model (Gigabyte Gaming OC); the next GRE costs R$ 6,494.10.
- The DDR5-5200 Z40 kit is R$ 60.14 under the C40 kit (3,939.01); same capacity, speed and CL by part number.
- One RTX 5070 Ti listing (Gigabyte "RTX 5070 16 GB") is mislabelled by the site and was ignored.

## LGA1700 DDR4 and extra CPUs (same day, for video 195)

Raw data: `lga1700-and-cpus.tsv` (B760M boards and CPUs, every page in the sitemap that matched; the memory type in brackets is read from the page).

| Part | PIX R$ |
|---|---|
| Core i5-14400F / i5-14600KF / i7-12700KF | 979.99 / 1,299.99 / 1,499.99 |
| Core Ultra 5 250KF Plus / 250K | 1,299.99 / 1,379.99 |
| Ryzen 5 5600X / Ryzen 7 5700X | 999.39 / 999.99 |
| B760M DDR4: MSI B760M-E Pro / MSI PRO B760M-A WiFi / Asus Prime B760M-K D4 | 669.99 / 679.99 / 681.90 |

- CPU + board: i5-14600KF with the MSI PRO B760M-A WiFi R$ 1,979.98; 5800X3D with the MSI B550M Pro-VDH WiFi R$ 2,748.89 (R$ 768.91 more). No B760 board has VRM data here.

## Floor of a new build

A Ryzen 5 5600 (with its own cooler, whose presence was not checked), MSI B550M Pro-VDH, 16GB DDR4, NM790 512GB, Montech X5 and MWE Gold 750 V3 cost R$ 4,348.85 without a GPU.
R$ 5,000 leaves too little for any card with a price here: the cheapest is the Arc B570 at R$ 2,299.99.

## Relevance to the build

- The 7600X is R$ 110 cheaper than the 7600 and 2-3% faster (video 187), so it is the AM5 base on this date.
- AM5 shared parts now cost R$ 8,619.76 (7600X, DDR5-5200 CL40).
