# 13 · KaBuM! and PC Build Wizard: upgrade prices, 2026-11-23

- **Sources:** KaBuM! search pages (`kabum.com.br/busca/<query>`) and the X profile of PC Build Wizard (https://x.com/pcbuildwizard), a Brazilian deals channel
- **Read on:** 2026-11-23 with `curl`/`urllib`, logged out
- **Affiliate disclosure:** PC Build Wizard earns a commission on purchases ("Como associado da Amazon, recebo comissão por compras efetuadas"); its links carry affiliate tags. Its star ratings came with no test method on the posts read, so they count as price evidence only.
- **Raw data:** `sources/sheets/20261123_kabum-upgrade-prices/` (`search.tsv`, `search-extra.tsv`; broad searches include some unrelated items) and `sources/sheets/20261123_pcbuildwizard-x/posts.tsv`
- **Limits:** logged out, X returned the five latest posts and only the first entry of each top 10; the Telegram group has no public web view. The GPU, CPU, board and PSU lists were not read. The connection to the user's browser failed ("permission-blocked"), and meupc.net's search API answered 401, so sheet 02 prices were not refreshed. Pichau and Terabyte answered 403 to `curl`.

## KaBuM! CPUs, boards and memory

"KaBuM!" means sold by the store; other names are marketplace sellers.

| Part | PIX (R$) | Seller | Other offers (R$) |
|---|---|---|---|
| Ryzen 5 7600 | 1,714.25 | Rede Matrix | 999.99 on meupc.net on 2026-11-19 (sheet 02) |
| Ryzen 5 7600X | 1,079.90 | Gigantec | KaBuM! 1,089.99 |
| Ryzen 5 9600X | 1,199.99 | KaBuM! | KaBuM! 1,434.54; Terabyte 1,624.99; Gigantec 1,844.19 |
| **Ryzen 7 7800X3D** | **1,679.99** | KaBuM! | Gigantec 1,839.90 |
| Ryzen 7 7700X3D | 1,834.99 | KaBuM! | Aqui Que Tem 2,914.29 |
| **Ryzen 7 9800X3D** | **2,149.99** | KaBuM! | HD Store 2,599.00; Terabyte 3,179.99; with a water cooler 3,870.71 |
| Ryzen 7 9850X3D | 3,499.99 | KaBuM! | |
| Ryzen 7 5800X3D (AM4) | 1,899.99 | KaBuM! | Kometa 2,201.92 |
| Ryzen 5 7500F, 7600X3D | not found | | |
| ASRock B850M Pro-A | 791.30 | Gigantec | TH Informática 1,484.32 |
| Gigabyte B850M Gaming X WiFi6E | 1,299.90 | Gigantec | TH Informática 1,778.07 |
| Corsair 32GB (2x16) DDR5-6000 CL38, gray (CMK32GX5M2D6000Z38) | 4,239.99 | KaBuM! | RGB 4,359.99 |
| Corsair 32GB (2x16) DDR5-5200 CL40 (CMK32GX5M2B5200C40) | 4,269.99 | KaBuM! | TH Informática 5,541.18 |

## KaBuM! GPUs (cheapest offer found)

| GPU | PIX (R$) | Seller |
|---|---|---|
| RX 9060 XT 16GB (Asus Prime OC) | 4,564.99 | Terabyte |
| RX 9070 GRE (ASRock Steel Legend) | 8,931.78 | Vixe |
| RX 9070 (Gigabyte Gaming OC) | 6,599.99 | KaBuM! |
| RX 9070 XT (Gigabyte Gaming) | 7,318.44 | KaBuM! |
| RTX 5070 (Gainward Python III) | 6,099.99 | KaBuM! |
| RTX 5070 Ti (MSI Ventus 3x OC) | 8,949.00 | Login Informática |

These are one marketplace's offers, not proof of a market-wide rise over sheet 02.

## PC Build Wizard posts

| Product | PIX (R$) | Store | 90-day low | 90-day median |
|---|---|---|---|---|
| Ryzen 7 5800X3D (4 stars) | 1,899.99 (1,709.99 with coupon JUNINHO) | Pichau | not shown | 2,049.99 |
| Lian Li Vector V100 Black (first case listed, 5 stars) | 429.99 | Terabyte | 380.00 | 414.33 |
| DeepCool LP360 ARGB 360 mm AIO (first cooler listed, 5 stars) | 429.14 | Guerra Digital | 429.14 | 429.14 |

## Relevance to the build

- The 7800X3D is cheaper than the 7700X3D and the AM4 5800X3D, so the 7700X3D has no place. It costs R$ 190 over the 7600X3D's sheet 02 price.
- The 9800X3D costs R$ 470 over the 7800X3D.
- DDR5-6000 CL38 costs R$ 30 less than DDR5-5200 CL40 in the same store on the same day.
- The 5800X3D replaces the 5700X3D (R$ 2,471.00, sheet 02) as the AM4 option.
- The Vector V100 and LP360 have no test in this repo; no change to the case or cooler.
