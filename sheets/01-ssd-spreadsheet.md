# 01 · SSD spreadsheet: best SSDs for the Brazilian market

- **Source:** Google Sheet "🐴 Spreadsheet / Planinha - SSDs"
- **URL:** https://docs.google.com/spreadsheets/d/1jFDhjAk2jpMycR9cWueaOT1953vTAVjiCHLFDZ7dLoo/edit?gid=989011248
- **Updated:** 2026-11-15 (tab "Promoção Aliexpress 11-11"); 2024-07-16 (tab "Amazon BR", header "07/16/2024")
- **Read on:** 2026-11-17, through the user's logged-in Chrome (the sheet does not export without a Google login)
- **Raw data:** `sources/sheets/20261115_ssd-spreadsheet/` (`aliexpress.tsv`, `amazon.tsv`), one row per sheet row, with every store and review link and a `tier` column decoded from the row colour

## Context

- A curated SSD list for Brazilian buyers, by store (AliExpress, Mercado Livre, Kabum, Pichau, Terabyte, Amazon BR), with controller, NAND, DRAM or HMB, PS5 support and whether AliExpress import tax applies.
- The sheet does not name its author. The Amazon coupon code is `RANGELPRIME` ("RANGEL PRIME - A PARTIR DE R$400").
- Review links point to The Overclocking Page (theoverclockingpage.com, "TOCP") and YouTube; a Teamgroup MP33 Pro row cites "Gabriel Ferraz - SX8200 Pro" and a heatsink row cites "Test de Dissipadores NVMe - Gabriel Ferraz".
- **Affiliate links:** the store links are marked "Link Comissionado" (commission links), so the author earns from purchases. The tiers are the author's judgement, not benchmark numbers.
- The AliExpress tab has **no prices**; the 11-11 sale coupon codes are recorded only in the TSV, since they expire.
- The Amazon BR tab has prices, but from **July 2024**; they predate the 2025-2026 memory shortage (video 05) and only show the price ladder between models of that time.
- Out of scope, kept only in the TSV: enclosures, adapters, NVMe heatsink list, a Blackview phone, network and electronics tools.

## Tier legend (row colour)

The sheet uses two colour legends: one for PCIe 5.0 drives and one for everything else.

| Section | Colour | Tier in this note | Sheet's wording |
|---|---|---|---|
| PCIe 5.0 | magenta | best | "Os melhores que existem no mercado" |
| PCIe 5.0 | green | top, not best | "Tops de Linha mas ainda não são os melhores" |
| PCIe 5.0 | yellow | mid-range | "Os intermediários" (no PCIe 5.0 row uses it) |
| Other | green | performance | "Excelente desempenho para trabalho e atividades casuais" |
| Other | yellow | value | "Voltado ao custo benefício" |
| Other | orange | bulk storage / secondary | "Voltado a armazenamento bruto / disco secundário" |

## Warnings written in the sheet

| Model | Sheet's warning |
|---|---|
| Kingston NV3 | Listed for 500GB only; controller and NAND "Só Deus Sabe a variante que você pegar" (the variant is a lottery) |
| Teamgroup MP44 | "Não o MP44L" (not the MP44L); the linked TOCP review title says it has "muitas variantes" |
| Teamgroup MP33 Pro | "Evite a versão 'não pro'" |
| WD Blue SA510 | 2TB and 4TB only; "Evitar 250GB até 1TB" |
| Team Group T-Force Vulcan Z | "Evitar QLC" |
| Lexar NQ100 | "Apenas p/ disco secundário"; NAND "Só deus sabe" |
| XPG SX8200 Pro | Components "Só Deus Sabe" |
| Samsung 9100 Pro | "Melhor Gen5 do mercado" |
| WD Red SA500 | "SSD Perfeito para NAS/Server" |
| Samsung SM883 (used) | 99% health, about 100 days of use |

## Tables

Values as in the sheet (Portuguese SIM/NÃO kept). Store and review links are in the TSV.
The sheet spreads stores over the last columns, so "Link, review or note" holds a second store, a review title or a note depending on the row.

## AliExpress tab (updated 2026-11-15)

### SSDs Servidores

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| performance | SSD Intel DC P3600 (Add-in-Card / PCIe) | PCIe 3.0x4 | 1.6TB | Intel CH29AE41AB0 + MLC 20nm Intel | DRAM | NÃO | NÃO | Mercado Livre | <--- Produto novo no ML | — |
| performance | SSD Samsung SM883 (SATA 2.5") | SATA 6Gb/s | 960GB | Samsung MJX + Samsung MLC 64-L | DRAM | NÃO | NÃO | Mercado Livre | <--- Produto COM 99% de saude e pouco tempo de uso (~100 dias) | — |

### SSDs M.2 2230 (p/ Steam Deck / Rog Ally etc)

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| performance | SSD Kioxia BG6 (2230) | PCIe 4.0 | 512GB | SMI SM2268XT + Kioxia BiCS5/6 TLC | HMB | SIM | NÃO | ML - Kioxia BG6 | OLX - Usado | — |
| performance | SSD SK Hynix BC711 | PCIe 3.0 | 512GB | SK Hynix Cepheus 2 + TLC 128-layers | DRAM | NÃO | NÃO | ML - BC711 512GB | — | — |
| value | SSD Fanxiang S700M | PCIe 4.0 | 512GB | MAP1602 + TLC ???? | HMB | SIM | SIM | Aliexpress | — | — |
| performance | SSD Hiksemi Future S (2230) | PCIe 4.0 | 1TB | MAP1602 + YMTC 232-L TLC | HMB | SIM | NÃO | Mercado Livre | — | — |

### Brasil - SSDs PCIe 5.0 x4

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| best | SSD WD Black SN8100 | PCIe 5.0 | 1TB-8TB | SM2508 + Kioxia BiCS8 TLC | DRAM | SIM | NÃO | Amazon | Mercado Livre | 4TB No ML ta mais barato |
| best | SSD Kingston Fury Renegade G5 | PCIe 5.0 | 1TB-8TB | SM2508 + Micron TLC B58R 232-L | DRAM | SIM | NÃO | Kabum | — | — |
| top, not best | SSD Corsair MP700 Pro | PCIe 5.0 | 1TB-4TB | Phison E26 + Micron TLC B58R 232-L | DRAM | SIM | NÃO | Kabum | — | — |
| best | SSD Lexar NM1090 Pro | PCIe 5.0 | 1TB-8TB | SM2508 + Micron TLC B58R 232-L | DRAM | SIM | NÃO | Pichau | — | — |
| best | Samsung 9100 Pro | PCIe 5.0 | 1TB-8TB | Samsung Presto + Samsung V8 TLC | DRAM | SIM | NÃO | Amazon | WAZ | Melhor Gen5 do mercado |
| top, not best | Crucial T700 | PCIe 5.0 | 1TB-4TB | Phison E26 + Micron B58R TLC | DRAM | SIM | NÂO | Mercado Livre | — | — |
| best | SSD Movespeed 14000 MB/s | PCIe 5.0 | 1TB-4TB | SM2508 + Micron TLC B58R 232-L | DRAM | SIM | NÃO | Aliexpress | — | — |
| best | SSD PNY CS3150 | PCIe 5.0 | 1TB-4TB | Phison E26 + Micron B58R TLC | DRAM | SIM | NÃO | Mercado Livre | — | — |
| top, not best | SSD Upgamer | PCIe 5.0 | 1TB | "SM2508 + TLC" (Possivelmente) | DRAM | SIM | NÂO | Mercado Livre | — | — |
| top, not best | SSD Hiksemi Future Core | PCIe 5.0 | 2TB | "SM2508 + TLC" Micron/Kioxia | DRAM | SIM | NÂO | Amazon | — | — |
| top, not best | SSD Crucial P510 | PCIe 5.0 | 1TB | Phison E31T + TLC Micron276-Layers | HMB | SIM | NÃO | Amazon 2TB (Importado) | — | — |

### Aliexpress - SSDs PCIe 4.0 x4

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| value | SSD Kootion X16 Plus | PCIe 4.0 | 1TB-2TB | MAP1602 + YMTC 232-Layers QLC/TLC | HMB | SIM | NÃO | Aliexpress - 1TB | — | — |
| value | SSD Kootion X16S | PCIe 4.0 | 1TB-2TB | MAP1602 + YMTC 232-Layers TLC | HMB | SIM | NÃO | Aliexpress | — | — |
| performance | SSD Movespeed 7400 MBps | PCIe 4.0 | 512GB - 4TB | MAP1602 + YMTC 232-Layers | HMB | SIM | NÃO | Aliexpress (1TB e 2TB) | Aliexpress (4TB) | — |
| performance | Netac NV7000-T | PCIe 4.0 | 512GB-4TB | MAP1602 + YMTC 232-Layers QLC/TLC | HMB | SIM | SIM | Aliexpress | — | — |
| bulk storage / secondary | Netac NV7000-Q | PCIe 4.0 | 512GB-4TB | MAP1602 + YMTC 232-Layers QLC | HMB | SIM | SIM | Aliexpress | — | — |

### OUTRAS LOJAS - SSDs PCIe 4.0 x4

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| performance | SSD Samsung 990 Pro | PCIe 4.0 | 512GB-4TB | PASCAL + Samsung V7/V8 TLC | DRAM | SIM | NÃO | Mercado Livre | Amazon | Review 990 Pro |
| performance | Western Digital SN850X | PCIe 4.0 | 1TB | Triton MP16+ + Kioxia BiCS5 112-L TLC | DRAM | SIM | NÃO | Pichau | Kabum | Review SN850X |
| performance | Western Digital SN850X | PCIe 4.0 | 4TB | Triton MP16+ + Kioxia BiCS5 112-L TLC | DRAM | SIM | NÃO | Mercado Livre | — | Review SN850X |
| performance | Western Digital SN850X | PCIe 4.0 | 1TB | Triton MP16+ + Kioxia BiCS5 112-L TLC | DRAM | SIM | NÃO | GK Infostore | Mercado Livre (Menor preço 2TB) | Review SN850X |
| value | SSD Pichau Aldrin LP | PCIe 4.0 | 512GB-2TB | MAP1602 + YMTC 232-Layers QLC | HMB | SIM | NÃO | Pichau | Review Pichau Aldrin Pro | — |
| performance | SSD ADATA Legend 900 | PCIe 4.0 | 512GB-2TB | MAP1602 + TLC | HMB | SIM | NÃO | Pichau | Pichau | — |
| performance | Teamgroup A440 | PCIe 4.0 | 1TB | Phison E18 + Micron TLC 176-L | DRAM | SIM | NÃO | Pichau | Pichau | — |
| performance | SSD Lexar NM790 | PCIe 4.0 | 2TB | MAP1602 + YMTC 232-Layers TLC | HMB | SIM | NÃO | Pichau | — | — |
| performance | Corsair MP600 PRO XT | PCIE 4.0 | 1TB | Phison E18 + Micron TLC 176-L | DRAM | SIM | NÃO | Pichau | Pichau | — |
| performance | SSD Teamgroup C47 (C47 de 7GB/s) | PCIE 4.0 | 4TB | MAP1602 + YMTC 232-Layers TLC | HMB | SIM | NÃO | Pichau | Pichau | — |
| performance | SSD Kingston KC3000 | PCIE 4.0 | 512GB-4TB | Phison E18 + Micron TLC 176-L | DRAM | SIM | NÃO | Terabyteshop | Kabum | — |
| performance | SSD Kingston Fury Renegade | PCIE 4.0 | 512GB-4TB | Phison E18 + Micron TLC 176-L | DRAM | SIM | NÃO | Terabyteshop | Kabum | Review KC3000 |
| value | SSD Crucial T500 | PCIE 4.0 | 500GB-4TB | Phison E25 + Micron TLC 232-L | DRAM | SIM | NÃO | Amazon (1TB) | — | Review Fury Renegade |
| performance | SSD Western Digtial SN850X | PCIE 4.0 | 500GB-4TB | Triton MP16+ + Kioxia BiCS5 112-L TLC | DRAM | SIM | NÃO | Pichau | Kabum | Review SN850X |
| performance | SSD Western Digtial SN7100 | PCIE 4.0 | 500GB-1TB | Polaris 3 + Kioxia BiCS8 218-L | HMB | SIM | NÃO | Amazon | Amazon | — |
| value | SSD Kingston NV3 (500GB Apenas) | PCIe 4.0 | 500GB | Só Deus Sabe a variante que você pegar | HMB | SIM | NÃO | Pichau | Pichau | — |
| performance | SSD Redragon Cynder | PCIe 4.0 | 512GB | MAP1602 + TLC ou QLC | HMB | SIM | NÃO | Pichau | — | — |
| performance | SSD Redragon Blaze | PCIe 4.0 | 512GB | MAP1602 + YMTC 232-L TLC | HMB | SIM | NÃO | Pichau | Review Redragon Blaze 512GB | — |
| performance | Teamgroup MP44(Não o MP44L) | PCIe 4.0 | 1TB-2TB | MAP1602 + YMTC 128-L TLC | HMB | SIM | NÃO | Pichau | Review MP44 1TB | — |
| performance | SSD Lexar NQ790 | PCIe 4.0 | 1TB-2TB | MAP1602 + YMTC 128-L TLC | HMB | SIM | NÃO | Pichau | — | — |
| value | WD Blue SN580 | PCIe 4.0 | 2TB | WD + BiCS5 TLC | HMB | SIM | NÃO | Pichau | — | — |
| performance | Samsung 990 Pro 2TB Heatsink | PCIe 4.0 | 2TB | Samsung Pascal + Samsung V7 TLC | DRAM | SIM | NÃO | Mercado Livre | — | — |
| performance | SSD ADATA Legend 960 Max | PCIe 4.0 | 1TB-4TB | SM2264F + Micron B58R TLC | DRAM | SIM | NÃO | Pichau | Amazon | — |
| performance | WD SN850P 2TB (Parceria c/ PlayStation) | PCIe 4.0 | 2TB | Triton MP16+ + Kioxia BiCS5 112-L TLC | DRAM | SIM | NÃO | Mercado Livre | — | Review SN850X |
| value | WD Green SN3000 | PCIe 4.0 | 512-2TB | A101-000101-A1 + Kioxia BiCS8 218-L QLC | HMB | SIM | NÃO | Mercado Livre - 2TB | Amazon 1TB (Brazil) | — |
| performance | Western Digital SN850X | PCIe 4.0 | 1TB - 4TB | Triton MP16+ + Kioxia BiCS5 112-L TLC | DRAM | SIM | NÃO | Amazon (4TB) | Produto Novo e Lacrado | — |
| performance | SSD Hikvision Future | PCIe 4.0 | 1TB | MAP1602 + YMTC 232-Layers TLC | HMB | SIM | NÃO | Amazon | — | — |
| performance | SSD Hikvision HikSemi Future Lite | PCIe 4.0 | 2TB | MAP1602 + YMTC 232-Layers TLC | HMB | SIM | NÃO | Mercado Livre | Amazon | — |
| performance | SSD Redragon Cynder | PCIe 4.0 | 512GB | MAP1602 + YMTC 232-Layers TLC | HMB | SIM | NÃO | Kabum | TOCP - GD-703/GD-706 | — |
| performance | SSD Crucial P5 | PCIe 4.0 | 2TB | DM01B2 + Micron TLC 96-Layers | DRAM | SIM | NÃO | Amazon | — | — |
| performance | SSD Sandisk Extreme NV2 | PCIe 4.0 | 2TB | A101-000101-A1 + Kioxia BiCS5 112-L TLC | HMB | SIM | NÃO | GK Infostore | — | — |

### Aliexpress - SSDs PCIe 3.0 x4

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| value | Netac NV3000 | PCIe 3.0 x4 | 250GB-2TB | Múltiplos + TLC | HMB | NÃO | SIM | Aliexpress | — | — |
| bulk storage / secondary | SSD CRUCIAL P3 Plus | PCIe 3.0 x4 | 1TB | Phison E21T + Micron QLC 176-Layer | HMB | NÃO | SIM | Aliexpress | — | — |
| performance | SSD MOVESPEED | PCIe 3.0 x4 | 256GB-1TB | MAP1202 + YMTC 128-Layers CDT1B | HMB | NÃO | NÃO | Aliexpress | — | — |
| performance | SSD Kootion X15 Plus | PCIe 3.0 x4 | 256GB - 2TB | MAP1202 + YMTC 128-Layers CDT1B | HMB | NÃO | NÃO | Aliexpress | — | — |
| bulk storage / secondary | Netac NV3000-Q | PCIe 3.0 x4 | 512GB-2TB | Múltiplos + QLC | HMB | NÃO | SIM | Aliexpress | — | — |
| value | SSD CUSU NV3500Q | PCIe 3.0 x4 | 250GB-2TB | MAP1202 + YMTC QLC | HMB | NÃO | SIM | Aliexpress | — | — |

### OUTRAS LOJAS - SSDs PCIe 3.0 x4

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| value | Lexar NM620 | PCIe 3.0 x4 | 512GB-2TB | MAP1202 + Multiplas TLC | HMB | NÃO | NÃO | Pichau | — | — |
| value | Lexar NM610 Pro | PCIe 3.0 x4 | 512GB-2TB | MAP1202 + Multiplas TLC | HMB | NÃO | NÃO | Pichau | — | — |
| performance | Teamgroup MP33 Pro | PCIe 3.0 x4 | 2TB | Phison + TLC | DRAM | NÃO | NÃO | Pichau | Evite a versão "não pro" | — |
| performance | SSD XPG SX8200 Pro | PCIe 3.0 x4 | 512GB | Só Deus Sabe | DRAM | NÃO | NÃO | Pichau | Gabriel Ferraz - SX8200 Pro | — |
| performance | Samsung 970 Evo Plus | PCIe 3.0 x4 | 1TB | Pheonix/Elpis + Samsung TLC | DRAM | NÃO | NÃO | Mercado Livre | — | — |

### ALIEXPRESS - SSDs SATA 6Gbps

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| performance | SSD Kingston KC600 | SATA 6Gb | 256GB | SM2259 + 3D TLC | SIM | NÃO | SIM | Aliexpress | — | — |
| performance | SSD Samsung 870 EVO | SATA 6Gb | 250GB-8TB | MKX + 128-L V6 Samsung | SIM | NÃO | SIM | Aliexpress | — | — |
| bulk storage / secondary | SSD Samsung 870 QVO | SATA 6Gb | 1TB | MKX + 128-L V6 Samsung (QLC) | SIM | NÃO | SIM | Aliexpress | — | — |
| bulk storage / secondary | SSD Kootion X12 | SATA 6Gb | 250GB-2TB | Múltiplos + TLC/QLC | NÃO | NÃO | SIM | Aliexpress | — | — |
| bulk storage / secondary | SSD Netac N530S | SATA 6Gbs | 128GB-2TB | Múltiplos + TLC/QLC | NÃO | NÃO | SIM | Aliexpress | — | — |
| bulk storage / secondary | Netac "Grey" (Cinza) SSD | SATA 6Gbs | 128GB-2TB | Silicon Motion + TLC/QLC | NÃO | NÃO | SIM | Aliexpress | — | — |
| performance | SSD WD Blue SA510 (Apenas 2TB e 4TB) | SATA 6Gb | 1TB | Marvel / SMI + Kioxia TLC | SIM | NÃO | NÃO | — | — | — |

### OUTRAS LOJAS - SSDs SATA 6Gbps

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| performance | SSD Kingston KC600 | SATA 6Gb | 256GB-2TB | SM2259 + Micron TLC 96/176-Layers | SIM | NÃO | NÃO | Mercado Livre | — | — |
| performance | SSD Samsung 870 EVO | SATA 6Gb | 256GB-8TB | MKX + 128-L Samsung V6 TLC | SIM | NÃO | NÃO | Mercado Livre | Link Secundário | — |
| bulk storage / secondary | SSD Samsung 870 QVO | SATA 6Gb | 1TB-8TB | MKX + 128-L V6 Samsung (QLC) | SIM | NÃO | NÃO | Mercado Livre | — | — |
| performance | SSD Adata SU800 | SATA 6Gb | 256GB-2TB | SMI + TLC | SIM | NÃO | NÃO | Pichau | — | — |
| performance | SSD Kingston KC600 | SATA 6Gb | 256GB-2TB | SM2259 + Micron TLC 96/176-Layers | SIM | NÃO | NÃO | Mercado Livre (1TB) | — | — |
| value | SSD Team Group T-Force Vulcan Z (Evitar QLC) | SATA 6Gb | 256GB-2TB | SMI + Várias TLC | NÃO | NÃO | NÃO | Pichau | — | — |
| performance | SSD WD Blue SA510 (Apenas 2TB e 4TB) | SATA 6Gb | 2TB-4TB | Marvel / SMI + Kioxia TLC | SIM | NÃO | NÃO | Mercado Livre | Kabum | Evitar 250GB até 1TB |
| performance | SSD WD Red SA500 | SATA 6Gb | 250GB-4TB | Marvell + Kioxia TLC | SIM | NÃO | NÃO | Pichau | Mercado Livre | SSD Perfeito para NAS/Server |
| performance | SSD Enterprise Samsung PM883 | SATA 6Gb | 480GB | Samsung MJX Maru + Samsung TLV V4 | SIM | NÃO | NÃO | Kabum | — | — |
| performance | SSD WD Red SA500 M.2 | SATA 6Gb | 960GB | Marvel 88SS1074 + Kioxia BiCS5 TLC | SIM | NÃO | NÃO | Amazon | — | — |
| bulk storage / secondary | SSD Lexar NQ100 (apenas p/ disco secundário) | SATA 6Gb | 960GB | Só deus sabe | NÃO | NÃO | NÃO | Pichau | — | — |

### External SSDs / Pen Drives

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM / HMB | PS5 | Import tax | Link | Link, review or note | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| performance | Kootion X1max | USB 3.2 Gen 2x2 20Gbps | 512GB-2TB | SM2320 + TLC | NÃO | SIM | NÃO | Aliexpress | — | — |
| performance | Kootion X6max | USB 3.2 Gen 2x2 20Gbps | 512GB-2TB | SM2320 + TLC | NÃO | SIM | NÃO | Aliexpress | — | — |
| value | Kootion U54 USB Drive | USB 3.2 Gen 1 (5Gbps) | 128GB-512GB | SM2320 + TLC | NÃO | SIM | NÃO | Aliexpress | — | — |
| performance | Kootion U52 USB Drive | USB 3.2 Gen 2 (10Gbps) | 256GB-1TB | SM2320 + TLC | NÃO | SIM | NÃO | Aliexpress | — | — |
| value | Kootion U600 USB Drive | USB 3.2 Gen 1 (5Gbps) | 128GB-512GB | SM2320 + TLC | NÃO | SIM | NÃO | Aliexpress | — | — |
| performance | Movespeed External SSD | USB 3.2 Gen 2 (10Gbps) | 128GB-2TB | SM2320 + TLC | NÃO | SIM | SIM | Aliexpress | — | — |
| performance | Movespeed External SSD SP20 | USB 3.2 Gen 2x2 20Gbps | 256GB-2TB | SM2320 + TLC | NÃO | SIM | SIM | Aliexpress | — | — |
| performance | Kootion External SSD 1Gbps | USB 3.2 Gen 2 (10Gbps) | 128GB-2TB | SM2320 + TLC | NÃO | SIM | SIM | Aliexpress | — | — |
| value | Movespeed External SSD | USB 3.2 Gen 1 (5Gbps) | 128GB-1TB | SM2320 + TLC | NÃO | SIM | SIM | Aliexpress | — | — |
| performance | Movespeed External SSD RX20M | USB 3.2 Gen 2x2 20Gbps | 1TB-4TB | SM2320 + TLC | NÃO | SIM | SIM | Aliexpress | — | — |
| bulk storage / secondary | Movespeed Pen Drive (150 MB/s) | USB 3.2 Gen 1 (5Gbps) | 32GB-512GB | TLC/QLC | NÃO | NÃO | SIM | Aliexpress | — | — |
| bulk storage / secondary | Movespeed Pen Drive (120 MB/s) | USB 3.2 Gen 1 (5Gbps) | 64GB-512GB | TLC/QLC | NÃO | NÃO | SIM | Aliexpress | — | — |
| value | SSD Kodak X200 | USB 3.1 Gen 1 (5Gbps) | 128GB-512GB | SM2320 + TLC | NÃO | NÃO | SIM | Aliexpress | — | — |
| bulk storage / secondary | Pen Drive Kodak K273 | USB 3.2 Gen 1 (5Gbps) | 64GB-128GB | MLC/TLC | NÃO | NÃO | SIM | Aliexpress | — | — |
| performance | SSD Externo Kingston XS1000 | USB 3.2 Gen 2 (10Gbps) | 1TB | SM2320G + TLC Kioxia BiCS5 | NÃO | SIM | NÃO | Kabum | — | — |
| performance | SSD Externo Movespeed ST10 | USB 3.2 Gen 2 (10Gbps) | 1TB~2TB | SM2320G + TLC YMTC | NÃO | SIM | NÃO | Aliexpress | — | — |

## Amazon BR tab (prices from 2024-07-16)

The tab title still reads "MELHORES SSDs do ALIEXPRESS"; the stores are Amazon BR. Prices are in R$ and from July 2024.

### Amazon - SSDs PCIe 4.0 x4

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM | PS5 | Price (Jul 2024) | Coupon | Import tax |
|---|---|---|---|---|---|---|---|---|---|
| performance | SSD Samsung 990 Pro | PCIe 4.0 x4 | 1TB | Samsung Pascal + Samsung 176-L | SIM | SIM | R$ 1.200,00 | RANGELPRIME | Não |
| performance | SSD Samsung 990 Pro | PCIe 4.0 x4 | 2TB | Samsung Pascal + Samsung 176-L | SIM | SIM | R$ 1.799,00 | RANGELPRIME | Não |
| performance | SSD Samsung 990 Pro | PCIe 4.0 x4 | 4TB | Samsung Pascal + Samsung 236-L | SIM | SIM | R$ 2.700,00 | RANGELPRIME | Não |
| performance | SSD Samsung 980 Pro | PCIe 4.0 x4 | 1TB | Samsung Elpis + Samsung 128-L | SIM | SIM | R$ 880,00 | RANGELPRIME | Não |
| performance | SSD Samsung 980 Pro | PCIe 4.0 x4 | 2TB | Samsung Elpis + Samsung 128-L | SIM | SIM | R$ 1.380,00 | RANGELPRIME | Não |
| performance | SSD Kingston Fury Renegade | PCIe 4.0 x4 | 500GB | Phison E18 + Micron TLC 176-L | SIM | SIM | R$ 425,00 | RANGELPRIME | Não |
| performance | SSD Kingston Fury Renegade | PCIe 4.0 x4 | 1TB | Phison E18 + Micron TLC 176-L | SIM | SIM | R$ 870,00 | RANGELPRIME | Não |
| performance | SSD Kingston Fury Renegade | PCIe 4.0 x4 | 2TB | Phison E18 + Micron TLC 176-L | SIM | SIM | R$ 1.430,00 | RANGELPRIME | Não |
| performance | SSD Kingston Fury Renegade | PCIe 4.0 x4 | 4TB | Phison E18 + Micron TLC 176-L | SIM | SIM | R$ 3.045,00 | RANGELPRIME | Não |
| performance | SSD Kingston KC3000 | PCIe 4.0 x4 | 512GB | Phison E18 + Micron TLC 176-L | SIM | SIM | R$ 565,00 | RANGELPRIME | Não |
| performance | SSD Kingston KC3000 | PCIe 4.0 x4 | 1TB | Phison E18 + Micron TLC 176-L | SIM | SIM | R$ 799,00 | RANGELPRIME | Não |
| performance | SSD Kingston KC3000 | PCIe 4.0 x4 | 2TB | Phison E18 + Micron TLC 176-L | SIM | SIM | R$ 1.548,00 | RANGELPRIME | Não |
| performance | SSD Kingston KC3000 | PCIe 4.0 x4 | 4TB | Phison E18 + Micron TLC 176-L | SIM | SIM | — | RANGELPRIME | Não |
| value | SSD Kingston NV2 | PCIe 4.0 x4 | 250GB | SM2267XT/E21T + TLC/QLC | NÃO (HMB) | SIM | R$ 218,00 | RANGELPRIME | Não |
| value | SSD Kingston NV2 | PCIe 4.0 x4 | 500GB | SM2267XT/E21T + TLC/QLC | NÃO (HMB) | SIM | R$ 302,00 | RANGELPRIME | Não |
| value | SSD Kingston NV2 | PCIe 4.0 x4 | 1TB | SM2267XT/E21T + TLC/QLC | NÃO (HMB) | SIM | R$ 465,00 | RANGELPRIME | Não |
| bulk storage / secondary | SSD Kingston NV2 | PCIe 4.0 x4 | 2TB | SM2267XT/E21T + TLC/QLC | NÃO (HMB) | SIM | R$ 875,00 | RANGELPRIME | Não |
| bulk storage / secondary | SSD Kingston NV2 | PCIe 4.0 x4 | 4TB | SM2267XT/E21T + TLC/QLC | NÃO (HMB) | SIM | R$ 2.100,00 | RANGELPRIME | Não |
| performance | SSD Crucial P5 Plus | PCIe 4.0 x4 | 1TB | Crucial DM02A1 + Micron TLC 176-L | SIM | SIM | R$ 467,00 | RANGELPRIME | Não |
| bulk storage / secondary | SSD Crucial P3 Plus | PCIe 4.0 x4 | 500GB | Phison E21T + Micron QLC 176-Layer | HMB | SIM | R$ 255,00 | RANGELPRIME | Não |
| bulk storage / secondary | SSD Crucial P3 Plus | PCIe 4.0 x4 | 1TB | Phison E21T + Micron QLC 176-Layer | HMB | SIM | R$ 379,00 | RANGELPRIME | Não |
| bulk storage / secondary | SSD Crucial P3 Plus | PCIe 4.0 x4 | 2TB | Phison E21T + Micron QLC 176-Layer | HMB | SIM | R$ 739,00 | RANGELPRIME | Não |
| value | WD SN770 | PCIe 4.0 x4 | 500GB | 20-82-10081 + BiCS5 112-L | HMB | SIM | R$ 398,00 | RANGELPRIME | Não |
| value | WD SN770 | PCIe 4.0 x4 | 1TB | 20-82-10081 + BiCS5 112-L | HMB | SIM | R$ 646,00 | RANGELPRIME | Não |
| value | WD SN770 | PCIe 4.0 x4 | 2TB | 20-82-10081 + BiCS5 112-L | HMB | SIM | R$ 1.129,00 | RANGELPRIME | Não |
| value | WD SN570 | PCIe 4.0 x4 | 500GB | 20-82-10081 + BiCS5 112-L | HMB | SIM | R$ 283,00 | RANGELPRIME | Não |
| value | WD SN570 | PCIe 4.0 x4 | 1TB | 20-82-10081 + BiCS5 112-L | HMB | SIM | R$ 626,00 | RANGELPRIME | Não |
| value | WD SN570 | PCIe 4.0 x4 | 2TB | 20-82-10081 + BiCS5 112-L | HMB | SIM | — | RANGELPRIME | Não |
| performance | SSD XPG Gammix S70 | PCIe 4.0 x4 | 1TB | Innogrit IG5236 + Micron TLC 176-L | SIM | SIM | R$ 860,00 | RANGELPRIME | Não |
| performance | SSD XPG Gammix S70 Blade | PCIe 4.0 x4 | 500GB | Innogrit IG5236 + Micron TLC 176-L | SIM | SIM | R$ 353,00 | RANGELPRIME | Não |
| performance | SSD XPG Gammix S70 Blade | PCIe 4.0 x4 | 1TB | Innogrit IG5236 + Micron TLC 176-L | SIM | SIM | — | RANGELPRIME | Não |
| performance | SSD XPG Gammix S70 Blade | PCIe 4.0 x4 | 2TB | Innogrit IG5236 + Micron TLC 176-L | SIM | SIM | R$ 810,00 | RANGELPRIME | Não |
| performance | WD SN850X | PCIe 4.0 x4 | 1TB | 20-82-10035 + BiCS5 112-L | SIM | SIM | R$ 649,00 | RANGELPRIME | Não |
| performance | WD SN850X | PCIe 4.0 x4 | 2TB | 20-82-10035 + BiCS5 112-L | SIM | SIM | R$ 1.104,00 | RANGELPRIME | Não |
| performance | WD SN850X | PCIe 4.0 x4 | 4TB | 20-82-10035 + BiCS5 112-L | SIM | SIM | R$ 2.899,00 | RANGELPRIME | Não |
| performance | SSD Corsair MP600 MPX | PCIe 4.0 x4 | 1TB | Phison E18 + Micron TLC 176-L | SIM | SIM | R$ 798,00 | RANGELPRIME | Não |
| performance | SSD Corsair MP600 MPX | PCIe 4.0 x4 | 2TB | Phison E18 + Micron TLC 176-L | SIM | SIM | R$ 1.459,00 | RANGELPRIME | Não |
| performance | SSD Corsair MP600 MPX | PCIe 4.0 x4 | 4TB | Phison E18 + Micron TLC 176-L | SIM | SIM | — | RANGELPRIME | Não |

### Amazon - SSDs PCIe 3.0 x4

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM | PS5 | Price (Jul 2024) | Coupon | Import tax |
|---|---|---|---|---|---|---|---|---|---|
| bulk storage / secondary | SSD CRUCIAL P3 | PCIe 3.0 x4 | 512GB | Phison E21T + Micron QLC 176-Layer | HMB | NÃO | R$ 349,00 | RANGELPRIME | NÃO |
| bulk storage / secondary | SSD CRUCIAL P3 | PCIe 3.0 x4 | 1TB | Phison E21T + Micron QLC 176-Layer | HMB | NÃO | R$ 463,00 | RANGELPRIME | NÃO |
| bulk storage / secondary | SSD CRUCIAL P3 | PCIe 3.0 x4 | 2TB | Phison E21T + Micron QLC 176-Layer | HMB | NÃO | R$ 657,00 | RANGELPRIME | NÃO |

### Amazon - SSDs SATA 6Gbps

| Tier | Model | Interface | Capacity | Controller + NAND | DRAM | PS5 | Price (Jul 2024) | Coupon | Import tax |
|---|---|---|---|---|---|---|---|---|---|
| performance | SSD Kingston KC600 | SATA 6Gb | 256GB | SM2259 + 3D TLC | SIM | NÃO | R$ 165,50 | — | Não |
| performance | SSD Kingston KC600 | SATA 6Gb | 512GB | SM2259 + 3D TLC | SIM | NÃO | R$ 229,09 | — | Não |
| performance | SSD Samsung 870 EVO | SATA 6Gb | 250GB | MKX + 128-L V6 Samsung | SIM | NÃO | R$ 444,00 | — | Não |
| performance | SSD Samsung 870 EVO | SATA 6Gb | 500GB | MKX + 128-L V6 Samsung | SIM | NÃO | R$ 459,00 | — | Não |
| performance | SSD Samsung 870 EVO | SATA 6Gb | 1TB | MKX + 128-L V6 Samsung | SIM | NÃO | R$ 1.139,00 | — | Não |
| performance | SSD Crucial MX500 | SATA 6Gb | 250GB | SM2259 + B47R | SIM | NÃO | R$ 323,00 | — | Não |
| performance | SSD Crucial MX500 | SATA 6Gb | 500GB | SM2259 + B47R | SIM | NÃO | R$ 420,00 | — | Não |
| performance | SSD Crucial MX500 | SATA 6Gb | 1TB | SM2259 + B47R | SIM | NÃO | R$ 526,00 | — | Não |
| value | SSD Samsung 870 QVO | SATA 6Gb | 1TB | MKX + 92-L V5 Samsung QLC | SIM | NÃO | R$ 898,00 | — | Não |

## Relevance to the build

- **The build had no SSD pick.** This sheet is the first source on storage, and it targets the Brazilian market directly.
- **System drive:** a 1TB-2TB PCIe 4.0 TLC drive from the sheet's "performance" tier.
  - With DRAM: WD SN850X, Kingston KC3000 / Fury Renegade, Samsung 990 Pro; the Crucial T500 (DRAM) sits in "value".
  - Without DRAM (HMB), still "performance": Lexar NM790, HikSemi Future / Future Lite, Redragon Blaze, Teamgroup MP44 (not the MP44L), WD SN7100; on AliExpress, Movespeed 7400 and Netac NV7000-T.
- **Avoid as the system drive:** the "bulk storage / secondary" tier, which is mostly QLC (Netac NV7000-Q, Crucial P3 and P3 Plus, Samsung 870 QVO, Kingston NV2 at 2TB-4TB), and drives the sheet flags as variant lotteries (Kingston NV3, Teamgroup MP44L).
- **PCIe 5.0:** the sheet lists Gen5 drives only from Brazilian stores and rates the Samsung 9100 Pro the best.
  Whether a Gen5 drive helps gaming over Gen4, and how hot it runs in a 40°C room, is not in the sheet; the expectation of a small gaming gain and a need for a heatsink is general knowledge, not evidence here.
- **Prices:** the sheet gives no current prices (AliExpress tab) or only July 2024 prices (Amazon BR tab), so Brazilian SSD prices stay an open item.
- **Bias:** the store links pay the author a commission, and the tiers are judgement without published numbers; the linked TOCP reviews hold the measurements.
