# 10 · Roundup B650: 35 placas-mãe (2023)

- **Canal:** Hardware Unboxed (Steve)
- **Título:** AMD B650 Roundup: 35 Motherboards Tested, Complete Buying Guide
- **URL:** https://www.youtube.com/watch?v=ZtHOOyWYiic
- **Data:** 2023-06-24
- **Transcrição:** `sources/transcripts/20230624_amd-b650-roundup-35-motherboards-tested-complete-b_ZtHOOyWYiic/`

> Dados de 2023. Preços e BIOS mudaram desde então. Os vídeos 11, 12 e 13 têm dados mais novos.

## Setup de teste

- Gabinete Gigabyte Aorus C500 Glass, AIO Aorus WaterForce X 360.
- CPU: Ryzen 9 7950X (170 W) com Cinebench R23 em loop por 1 hora.
- Pico de temperatura do PCB traseiro medido com termopar tipo K. Ambiente fixo em 21°C (não é delta sobre o ambiente).

## Critério do criador

- VRM abaixo de 70°C: indiferente. Abaixo de 80°C: muito aceitável.
- **Acima de 90°C: evitar, principalmente em clima quente.**

## Placas avaliadas (preço em US$ na época)

| Placa | Preço | VRM Vcore | Avaliação |
|---|---|---|---|
| Gigabyte B650M K | 120 | MOSFETs discretos | Evitar |
| **ASRock B650M HDV/M.2** | **125** | 8x 50A power stages | **Melhor entrada**; PCIe 5.0 M.2, só 2 slots de RAM |
| Gigabyte B650M DS3H | 150 | Sólido | Bom; 4 slots de RAM, sem PCIe 5.0 |
| MSI Pro B650M-A WiFi | 160 | 8x 55A | Bom; B650 mais barata com Wi-Fi |
| Asus Prime B650M-A WiFi / Prime B650-Plus | — | MOSFETs discretos | **Mais de 100°C. Evitar.** |
| Asus Prime B650M-A WiFi II | 190 | MOSFETs discretos | Fraca pelo preço |
| ASRock B650 PG Lightning (ATX) | 190 | 14x 60A | **Melhor valor ATX** (sem Wi-Fi) |
| ASRock B650M PG Riptide WiFi | 190 | 12x 50A | Bom |
| Gigabyte B650M Aorus Elite AX | 190 | 12x 60A | Bom |
| MSI Pro B650-P WiFi | 190 | 12x 75A | Bom, sem PCIe 5.0 |
| **Gigabyte B650M Aorus Pro AX** | **210** | 12x 70A | **Melhor mATX** |
| Gigabyte B650 Aorus Elite AX | 220 | 14x 70A | Muito boa |
| MSI MAG B650 Tomahawk WiFi | 220 | — | Muito boa; cerca de 5°C mais fria que a PG Lightning |
| ASRock B650E PG Riptide WiFi | 240 | 14x 60A | Melhor valor B650E |
| Asus ROG Strix B650E-F Gaming WiFi | 280 | 80A | Melhor B650E completa |
| Asus ROG Strix B650E-E Gaming WiFi | 350 | — | Melhor high-end; VRM a 60°C com 7950X |
| ASRock B650E Taichi | 370 | 24x 105A | Exagero |
| Gigabyte B650E Aorus Master | 430 | 16x 105A | Cara demais |

## Resultado de VRM

- Aorus Master e Taichi são as mais frias. Vários modelos Aorus Pro/Elite ficam no começo dos 50°C.
- Só 3 placas devem ser evitadas para um CPU de 170 W, todas das linhas Asus Prime/Gigabyte K com MOSFETs discretos.

## Relevância para a build

- Mostra que a maioria das B650 com power stages aguenta até um Ryzen 9.
- O alerta sobre clima quente se aplica ao usuário (ambiente de 40°C).
