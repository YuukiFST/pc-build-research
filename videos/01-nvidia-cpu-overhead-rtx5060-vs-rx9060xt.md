# 01 · Nvidia CPU overhead: RTX 5060 vs RX 9060 XT vs RTX 5070 em CPUs fracas

- **Canal:** Hardware Unboxed (Steve)
- **Título:** Using an Old CPU? An RTX 5070 Might Be Pointless (CPU Scaling Benchmark)
- **URL:** https://www.youtube.com/watch?v=JlJVLV8a8Zs
- **Data:** 2026-11-03
- **Transcrição:** `sources/transcripts/20261103_using-an-old-cpu-an-rtx-5070-might-be-pointless-cp_JlJVLV8a8Zs/`

## Setup de teste

- GPUs: RTX 5060 8GB, RX 9060 XT 8GB, RTX 5070 12GB.
- CPUs: Ryzen 7 9800X3D, Ryzen 5 7600 (AM5, DDR5, PCIe 5.0), Ryzen 5 5600 (AM4, DDR4, PCIe 4.0), Ryzen 5 5500 (AM4, DDR4, PCIe 3.0).
- 1080p, foco em limitação de CPU. 10 jogos, cerca de 36 passadas por jogo (360 no total).

## Benchmarks por jogo

| Jogo | Resultado-chave |
|---|---|
| War Thunder (1080p high) | 9800X3D: 5070 35% > 9060 XT; 5060 10% > 9060 XT; todas > 400 FPS. 5500: 9060 XT 8% > 5060 e 5% > 5070. |
| Marvel Rivals | 9800X3D: 5070 42% > 9060 XT; 9060 XT 6% > 5060. 7600: 5070 só 23% à frente. 5600: 9060 XT 7% > 5060; 5070 só 7% > 9060 XT. 5500: 9060 XT 20% > 5060 e 17% > 5070. |
| Space Marine 2 | 9800X3D: 5070 127 FPS (21% > 5060, 31% > 9060 XT). 7600: 9060 XT 6% > 5060 (média), 10% (1% low), supera a 5070. 5600: 9060 XT 15% > 5060 (≈20% 1% low). 5500: 9060 XT 32% > 5060 (37% 1% low), 25% > 5070. |
| Hitman WoA | 9800X3D: 5070 245 FPS (1% low 128), 9060 XT 184, 5060 181. 7600: 5070 cai 44% para 136 FPS (1% low 74); 9060 XT 138 (1% low 77). 5600 / 5500: 9060 XT 124 / 106 FPS, 7-8% > 5070. |
| Battlefield 6 | 9800X3D: 5070 251 FPS (44% > 5060, 48% > 9060 XT). 7600: as três entre 167 e 169 FPS, 1% low melhor na Radeon. 5600: 9060 XT 156 vs 5070 151. 5500: GeForces 126 FPS (1% low 97); 9060 XT 143 (1% low 111), +13% média, +14% 1% low. |
| Horizon Zero Dawn Remastered | Problema de VRAM + PCIe x8 da 5060. 9800X3D: 9060 XT 27% > 5060 (47% no 1% low). 5600 (PCIe 4.0): 9060 XT até 61% mais rápida. 5500 (PCIe 3.0): 9060 XT mais que 2x; 5060 "completamente injogável", travando. |
| Gears of War E-Day | 9060 XT: 72 FPS com 9800X3D, 7600 e 5600; 70 com 5500. 5070: 97 (9800X3D), 96 (7600), 79 (5600), 67 (5500). No 5500: 1% low 53 (9060 XT) vs 45 (5070), +18%; +36% sobre a 5060. |
| Hogwarts Legacy | 9800X3D: 5070 133, 9060 XT 103, 5060 99. 7600: 5070 cai para 76; 9060 XT 91 (+20%). 5600: 9060 XT 76 vs 5070 68 (+12%; +17% sobre 5060). 5500: GeForces 60; 9060 XT 73 (1% low 44), até 26% mais rápida. |
| CoD Modern Warfare 4 | 9800X3D: 5070 237, 9060 XT 195, 5060 173. 7600: diferença da 5070 cai para 16 FPS. 5600: 9060 XT 187 vs 5070 175; 1% low 133, até 16% mais rápida. 5500: 9060 XT 167 FPS, 1% low ao menos 31% maior. |
| Stalker 2 | 9800X3D: 5070 120, 5060 86, 9060 XT 82. 7600: 5070 102. 5600: as três entre 75 e 78. 5500: 9060 XT 73 vs 5070 65 (+14%); 1% low 61 vs 52 (+20%). |

## Média de 10 jogos

| CPU | RX 9060 XT vs RTX 5060 | Observação |
|---|---|---|
| Ryzen 7 9800X3D | +2% | 5070 36-39% acima das duas |
| Ryzen 5 7600 | +8% (1% low ainda maior) | 5070 só 16% > 5060 e 7% > 9060 XT |
| Ryzen 5 5600 | até +17% (narração cita 12% na conclusão) | 9060 XT empata com 5070 |
| Ryzen 5 5500 | +24% média, +36% 1% low | 9060 XT 12% > 5070 (14% no 1% low) |

## Conclusões do criador

- O overhead de CPU é da arquitetura/driver Nvidia: afeta toda GeForce, inclusive com CPUs Intel.
- Não tem relação com Smart Access Memory / Resizable BAR.
- O Ryzen 5 5500 (cerca de US$90) rende como um Ryzen 5 3600 e tem só PCIe 3.0. O Ryzen 5 5600 custa cerca de US$150.
- O i5-10400F daria resultado parecido com o do 5500.
- Para quem tem CPU antiga ou fraca, Radeon é a melhor escolha, com 20-30% a mais em alguns jogos.
- Em jogos competitivos (CS, Apex, Valorant, Fortnite) a CPU importa mais que a GPU.

## Relevância para a build

- Sustenta a escolha da **RX 9060 XT em vez da RTX 5060**.
- A RTX 5060 usa PCIe x8: em AM4/PCIe 3.0-4.0 ela sofre quando estoura a VRAM.
- Com Ryzen 5 7600 a vantagem da 9060 XT é de 8%, e ela quase empata com a 5070.
