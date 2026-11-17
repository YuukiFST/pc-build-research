# 11 · B650 budget novas: a maioria é ruim (abril de 2024)

- **Canal:** Hardware Unboxed (Steve)
- **Título:** New AMD B650 Boards: Mostly CRAP! Budget B650 Roundup 2024
- **URL:** https://www.youtube.com/watch?v=naX-DnKekCM
- **Data:** 2024-04-13
- **Transcrição:** `sources/transcripts/20240413_new-amd-b650-boards-mostly-crap-budget-b650-roundu_naX-DnKekCM/`

## Setup de teste

- Gabinete Hyte Y70 Touch, AIO Arctic Liquid Freezer III 360.
- CPU: Ryzen 9 7950X com Cinebench 2024 em loop por 1 hora. Pico do PCB com termopar tipo K, ambiente fixo em 21°C.
- BIOS com AGESA nova: resultados não comparáveis com o vídeo de 2023.
- Referência de "aprovada": ASRock B650M HDV/M.2 (US$120): 84°C, mais de 5,1 GHz a 200 W, cerca de 2.100 pontos em 10 min (a transcrição automática corta o número: "2,1 4"), só 5% abaixo do melhor resultado possível.

## Resultados

| Placa | Preço (US$) | VRM Vcore | Resultado sob 1 h de carga |
|---|---|---|---|
| ASRock B650M HDV/M.2 | 120 | 8x 50A power stages | 84°C, passa |
| Gigabyte B650M DS3H | 150 | — | Excelente, desempenho de topo |
| MSI Pro B650M-A WiFi | 150 | 8x 55A | Passa |
| **ASRock B650M Pro RS** | 135 | 8x 50A | **Passa**, abaixo de 90°C, sem sustentar 200 W cheios |
| ASRock B650M PG Lightning (mATX) | cerca de 100 (estimado) | 6x 50A | No limite: 95°C, cerca de 2% de clock a menos. Limite de potência citado como 165 W e depois como 155 W na mesma narração. |
| MSI Pro B650M-P | 120 | 6 fases, MOSFETs discretos | Falha: limite de 135 W, mais de 90°C, 4.620 MHz, 1.918 pts |
| MSI Pro B650M-B | 135 | 6 fases discretas, sem dissipador | Falha: limite de 90 W, 3.980 MHz, 1.718 pts |
| Gigabyte B650M Gaming WiFi | cerca de 140 (estimado) | 5 fases discretas | Falha: cai para 100 W, 3.415 MHz, 1.384 pts. A DS3H rende quase 60% mais. |
| Gigabyte B650M D3HP | 120 | 5 fases discretas | Falha: 146 W, 3.570 MHz, 1.411 pts |
| ASRock B650M-H/M.2+ | 100 | 6x 50A, componentes inferiores | Falha: média de 122 W, 3.050 MHz, 1.473 pts |
| Asus Prime B650-Plus | — | Discretos | Falha: 112°C, 4.840 MHz, 1.849 pts |
| Gigabyte B650M K | 125 | 4 fases dobradas | Falha: 4.320 MHz, 186 W |
| Gigabyte B650M C V2 | — | 5 fases | **Pior B650**: cerca de 3 GHz, 1.120 pts |

## Conclusões do criador

- Com essas placas ruins, um 7950X roda mais de 20% mais devagar que na HDV.
- Teste curto engana: numa só passada a B650M K foi 28% mais rápida, porque ainda não tinha esquentado.
- Fabricantes anunciam suporte a Ryzen 9 de 170 W em placas que não aguentam.
- Ryzen 5 e Ryzen 7 provavelmente funcionam nas placas ruins, mas elas custam o mesmo ou mais que as boas e tiram o caminho de upgrade.

## Relevância para a build

- Mesmo com um Ryzen 5 7600, comprar uma placa que aguenta Ryzen 9 garante o upgrade futuro no AM5.
