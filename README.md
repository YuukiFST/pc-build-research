# pc-build-research

Pesquisa para escolher o PC gamer de melhor custo-benefício para 1080p (no máximo 1440p), com base em benchmarks publicados por reviewers de hardware.

## Recomendação atual

Ryzen 5 7600 + RX 9060 XT 16GB + Thermalright Phantom Spirit 120 SE + ASRock B850 Pro-A / B850M Pro RS + 32GB DDR5-6000 CL30.
Evidências, alternativas e pendências: [`analysis/build-recommendation.md`](analysis/build-recommendation.md).

## Estrutura

- `videos/`: uma nota por vídeo, com setup de teste, números dos benchmarks, conclusões do criador e relevância para a build.
- `analysis/`: a recomendação consolidada, com cada decisão ligada aos vídeos que a sustentam.
- `sources/transcripts/`: transcrições originais (`transcript.md` e `transcript.srt` com timestamps). As legendas são automáticas, então nomes e números podem ter erros de reconhecimento.

## Vídeos

| # | Tema | Canal | Data | Nota |
|---|---|---|---|---|
| 01 | Overhead de CPU da Nvidia: RTX 5060 vs RX 9060 XT vs RTX 5070 | Hardware Unboxed | 2026-11-03 | [nota](videos/01-nvidia-cpu-overhead-rtx5060-vs-rx9060xt.md) |
| 02 | Todos os Ryzen X3D de 6 e 8 núcleos | Hardware Unboxed | 2026-04-11 | [nota](videos/02-every-ryzen-x3d-6-8-core.md) |
| 03 | 5800X3D vs 9800X3D com dados de GPU | Hardware Unboxed | 2026-11-17 | [nota](videos/03-5800x3d-vs-9800x3d-real-world.md) |
| 04 | Air coolers novos de 2026 | Hardware Canucks | 2026-10-25 | [nota](videos/04-best-new-air-coolers-2026.md) |
| 05 | Melhores coolers de 2025 | Gamers Nexus | 2025-11-29 | [nota](videos/05-gn-best-cpu-coolers-2025.md) |
| 06 | Notebook RTX Spark N1X | JayzTwoCents | 2026-10-28 | [nota](videos/06-rtx-spark-laptop.md) |
| 07 | Air coolers para 9800X3D, 7800X3D e 5800X3D | Hardware Canucks | 2025-07-30 | [nota](videos/07-air-coolers-for-x3d.md) |
| 08 | Air coolers novos (abril de 2025) | Hardware Canucks | 2025-04-13 | [nota](videos/08-best-new-cpu-air-coolers-2025.md) |
| 09 | Cooler de US$49 vs caros | JayzTwoCents | 2025-04-20 | [nota](videos/09-49-dollar-cooler-vs-expensive.md) |
| 10 | Roundup B650: 35 placas | Hardware Unboxed | 2023-06-24 | [nota](videos/10-b650-roundup-35-boards-2023.md) |
| 11 | B650 budget novas | Hardware Unboxed | 2024-04-13 | [nota](videos/11-budget-b650-roundup-2024.md) |
| 12 | 56 placas B650: VRM | Hardware Unboxed | 2024-07-06 | [nota](videos/12-b650-56-boards-vrm-2024.md) |
| 13 | Guia de compra B650 para Zen 5 | Hardware Unboxed | 2024-07-13 | [nota](videos/13-b650-buying-guide-zen5.md) |
| 14 | Roundup B850 abaixo de US$200 | Hardware Unboxed | 2025-08-25 | [nota](videos/14-b850-roundup-sub-200.md) |

## Como adicionar um vídeo

1. Baixe a transcrição para `sources/transcripts/` com a skill `youtube-transcript` (`--out sources/transcripts`).
2. Crie `videos/NN-slug.md` no mesmo formato das notas existentes.
3. Atualize a tabela acima e `analysis/build-recommendation.md` se a evidência mudar alguma decisão.
