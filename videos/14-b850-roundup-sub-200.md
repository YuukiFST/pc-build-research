# 14 · Roundup B850 abaixo de US$200 (23 placas)

- **Canal:** Hardware Unboxed (Steve)
- **Título:** AMD B850 Motherboard Roundup: Sub $200 Models
- **URL:** https://www.youtube.com/watch?v=hLMTT7-rfeM
- **Data:** 2025-08-25
- **Transcrição:** `sources/transcripts/20250825_amd-b850-motherboard-roundup-sub-200-models_hLMTT7-rfeM/`

## Setup de teste

- Gabinete Antec Flux Pro.
- CPU: Ryzen 9 9950X com Cinebench 2024 em loop por 1 hora. Pico do PCB com termopar tipo K, ambiente fixo em 21°C.
- Também mediu clock médio, consumo total na tomada e pontuação no Cinebench.
- Memória: G.Skill DDR5-6000 CL30, DDR5-6000 CL26 e DDR5-8000.
- **A AMD encerrou a produção do chipset B650. A B850 vai substituí-lo.**

## Resultados de VRM (9950X, 1 h, ambiente a 21°C)

| Placa | Preço (US$) | VRM Vcore | Pico VRM | Avaliação |
|---|---|---|---|---|
| **ASRock B850 Pro RS** | 180 | 14x 80A | **54°C** | Melhor resultado |
| ASRock B850 Live Mixer WiFi | 190 | 14x 80A | 57°C | Passa; Wi-Fi 7 |
| ASRock B850 Riptide WiFi | 200 | 14x 80A | Top | Passa; Wi-Fi 7 |
| **ASRock B850 Pro-A** | **140** | **14x 80A** | Top | **Melhor valor ATX** |
| Gigabyte B850 Gaming X WiFi 6E | — | 12x 60A | Top | Passa |
| Gigabyte B850M Gaming X WiFi 6E | 160 | 10x 60A | Top | Passa; sem limite de potência |
| ASRock B850I Lightning WiFi (ITX) | 200 | — | 65°C | Passa; ITX B850 mais barata |
| Gigabyte B850M Aorus Elite WiFi 6E ICE | 185 | 12x 60A | 68°C | Passa |
| ASRock B850M Riptide WiFi | 170 | 12x 60A | — | Passa; Wi-Fi 7 |
| ASRock B850M Steel Legend WiFi | 180 | 12x 60A | — | Passa; versão branca da Riptide |
| MSI Pro B850M-P WiFi | 160 | 7 fases discretas | 76°C | Limite de 140 W, clock médio de 4,4 GHz. Sem o limite chega a **121°C**. A Aorus Elite ICE é 16% mais rápida. |
| MSI Pro B850M-A WiFi | 180 | 8x 80A | 77°C | Passa sem limite |
| **ASRock B850M Pro RS** | **150** | 8x 50A | **77°C** | Passa sem limite |
| ASRock B850M Pro-A | 140 | 8x 50A | — | Mesma placa da Pro RS sem dissipadores maiores |
| Gigabyte B850M DS3H | 150 | 8x 60A | — | Limite fixo de 170 W, não ajustável |
| MSI B850 Gaming Plus WiFi | 190 | Discretos | 82°C | 5°C acima da Pro B850M-A |
| Gigabyte B850 Eagle WiFi 6E | 165 | 8x 60A | 83°C | Sem limite; gigabit LAN |
| Gigabyte B850 Gaming WiFi 6 | 160 | 6x 60A | 85°C | **Evitar**: limite de 150 W e ainda assim 85°C |
| ASRock B850M-X / B850M-X R2.0 | 110 / 130 | 6x 50A | — | **Evitar para Ryzen 9**; ok para Ryzen 5/7 quando custava US$110 |
| Gigabyte B850M Eagle WiFi 6E | 165 | 8x 60A | **91°C** | Ruim: limite de 170 W e ainda assim 91°C |
| **Asus Prime B850 Plus WiFi** | cerca de 180 (est.) | Discretos | **110°C** | **Evitar** |
| **Asus Prime B850M-K** | cerca de 150 (est.) | 4 fases dobradas, discretos | **128°C** | **Evitar**; passou de 100°C em minutos |

## Memória e boot

- DDR5-6000 CL30 e DDR5-6000 CL26: funcionaram em todas as placas.
- DDR5-8000: **não deu POST** em ASRock B850M-X, B850M-X R2.0, Asus Prime B850M-K e Asus Prime B850 Plus WiFi.
- Boot entre 20 e 28 s (média de 3 testes) em todas.

## Conclusões do criador

- Abaixo de US$200, a Asus só tem B850 ruins. A Asus se recusou a enviar a linha Prime para teste.
- Melhor valor: **ASRock B850 Pro-A (US$140)**, VRM excepcional, sem Wi-Fi.
- mATX com Wi-Fi: Gigabyte B850M Gaming X WiFi 6E (160) → ASRock B850M Riptide WiFi (170, Wi-Fi 7) → MSI Pro B850M-A WiFi (180).
- mATX US$180: MSI Pro B850M-A WiFi, Gigabyte B850M Aorus Elite ICE e ASRock B850M Riptide WiFi empatam.
- ATX acima disso: ASRock B850 Pro RS ou Gigabyte B850 Gaming X WiFi 6E.
- Com Ryzen 5 ou Ryzen 7 o desempenho é praticamente igual em todas. A diferença aparece com Ryzen 9.

## Relevância para a build

- **Os testes são a 21°C ambiente. A 40°C, placas que já marcam 85-91°C podem passar de 100°C.** Prefira as que ficam abaixo de cerca de 80°C.
- Placa B850 é o padrão daqui para frente, porque a B650 saiu de produção.
