# Recomendação de build budget (1080p, no máximo 1440p)

Atualizado em 2026-11-17, com base nos vídeos 01 a 14.
Restrições do usuário: jogar em 1080p, no máximo 1440p, numa cidade onde a temperatura ambiente chega com frequência a 40°C.
Preços em US$ vêm dos vídeos (mercado dos EUA). Preços no Brasil ainda não foram levantados.

## Build atual

| Componente | Escolha | Alternativa |
|---|---|---|
| CPU | **Ryzen 5 7600** (AM5) | Ryzen 7 5700X3D (AM4), se DDR5 + placa AM5 estiverem proibitivas |
| GPU | **Radeon RX 9060 XT 16GB** | RX 9060 XT 8GB só se o orçamento for muito curto (ver ressalva) |
| Cooler | **Thermalright Phantom Spirit 120 SE** (cerca de US$40; versão prata sem RGB, cerca de US$10 mais barata) | Assassin Spirit V2 (cerca de US$16) só com ambiente fresco |
| Placa-mãe | **ASRock B850 Pro-A** (ATX, US$140) ou **ASRock B850M Pro RS** (mATX, US$150) | ASRock B850M Riptide WiFi (US$170) se precisar de Wi-Fi; B650M Pro RS / B650 Steel Legend WiFi se a B650 estiver mais barata |
| Memória | 32GB DDR5-6000 CL30 | — |
| Gabinete | Frente em mesh, 3 fans ou mais | — |

## Evidências por decisão

### GPU: RX 9060 XT em vez de RTX 5060

- Média de 10 jogos (vídeo 01): 9060 XT +2% com 9800X3D, +8% com Ryzen 5 7600, +24% (média) e +36% (1% low) com Ryzen 5 5500.
- A RTX 5060 usa PCIe x8. Com a VRAM estourada (Horizon Zero Dawn) a 9060 XT foi até 61% mais rápida em PCIe 4.0 e mais que 2x em PCIe 3.0 (vídeo 01).
- Com Ryzen 5 7600, a RTX 5070 fica só 7% acima da 9060 XT na média (vídeo 01). Pagar mais pela 5070 não compensa com CPU de entrada.
- Em 1440p, a 9060 XT vira o gargalo antes do 5800X3D, mesmo em Space Marine 2, um dos jogos mais pesados de CPU (vídeo 03).

**Ressalva sobre 16GB:** os vídeos testaram só a 9060 XT de 8GB.
A preferência por 16GB é inferência: o vídeo 01 mostrou travamentos por estouro de VRAM em placas de 8GB.

### CPU: Ryzen 5 7600

- O Ryzen 5 7600X entrega mais de 70% do desempenho do 9800X3D por menos da metade do preço; o 9800X3D custa 67% a mais por frame (vídeo 03).
- Uma GPU de nível 9060 XT não aproveita CPU top em 1080p ultra nem em 1440p (vídeo 03).
- O AM5 tem suporte oficial até 2027 ou mais (vídeo 12). Isso deixa caminho para um X3D depois.

**Alternativa 5700X3D (AM4):**
- O 5800X3D rende parecido com o 7500X3D, ou acima dele, em BF6 e ARC Raiders. Perde em jogos sensíveis a banda de memória (Spider-Man 2 -17%, Marvel Rivals -11 a 14%) (vídeo 02).
- O 5800X3D está em fim de vida. O 5700X3D é a opção disponível no AM4 (vídeo 07).
- Sem caminho de upgrade.

**Evitar:** Ryzen 5 5500 (PCIe 3.0, rende como um 3600, piora o overhead da Nvidia) (vídeo 01).

### Cooler: Phantom Spirit 120 SE, e não o cooler box

- Nenhum cooler de US$40 a mais de US$100 supera o Phantom Spirit 120 SE com consistência (vídeos 04 e 07).
- Phantom Spirit 120 EVO: 85°C contra 95°C do Noctua NH-U12S (US$100) num i9-14900K a 253 W (vídeo 09).
- A 38 dB, todos os coolers testados mantêm o Ryzen 5 7600X em 82°C ou menos (vídeo 08). Esse teste é em ambiente normal.
- Abaixo de 90°C, as CPUs AM5 mantêm o clock máximo. O cooler não muda o FPS (vídeo 07).
- **Ambiente de 40°C:** a temperatura da CPU sobe junto com a do ambiente (a GN mede "acima do ambiente", vídeo 05). Isso soma cerca de 15-18°C aos números de laboratório, e o cooler box perde a margem.
  Os números do cooler box (Wraith Stealth) vêm de conhecimento geral, não dos vídeos.

### Placa-mãe: ASRock B850 com power stages

- A AMD encerrou a produção do B650. A B850 é o padrão daqui para frente (vídeo 14).
- ASRock B850 Pro RS: 54°C com Ryzen 9 9950X. B850 Pro-A (US$140) tem o mesmo VRM de 14x 80A e ficou no topo (vídeo 14).
- ASRock B850M Pro RS: 77°C sem limite de potência (vídeo 14).
- **Ambiente de 40°C:** os testes são a 21°C. O criador recomenda evitar placas acima de 90°C, "principalmente em clima quente" (vídeo 10).
  Por isso a escolha fica entre placas que marcaram cerca de 80°C ou menos.
- Com Ryzen 5 o VRM quase não importa para o desempenho, mas uma placa que aguenta Ryzen 9 garante o upgrade (vídeos 11 e 14).

**Evitar:**
- Asus Prime B850M-K (128°C) e Prime B850 Plus WiFi (110°C) (vídeo 14).
- Gigabyte B850 Gaming WiFi 6 (limite de 150 W, 85°C), Gigabyte B850M Eagle WiFi 6E (91°C) (vídeo 14).
- MSI Pro B850M-P WiFi (limite de 140 W, 121°C sem o limite) (vídeo 14).
- B650: Asus Prime B650 (todas), Gigabyte B650M Gaming WiFi, B650M K, B650M D3HP, B650M C V2, MSI Pro B650M-P/B, ASRock B650M-H/M.2+ (vídeos 11, 12 e 13).

### Memória

- DDR5-6000 CL30 funcionou em todas as B850 testadas. DDR5-8000 falhou em 4 placas (vídeo 14).
- A GN relata RAM até 500% mais cara que um mês antes (vídeo 05). **Pode virar a balança para o AM4.**

## O que não muda a build

- Notebook RTX Spark: péssimo para jogos, US$3.499 com desempenho perto de uma RTX 5060 desktop (vídeo 06).

## Pendências

- [ ] Preços no Brasil: Ryzen 5 7600, Ryzen 7 5700X3D, RX 9060 XT 8GB/16GB, placas B850/B650 listadas, 32GB DDR5-6000 e 32GB DDR4-3200/3600.
- [ ] Comparar o custo total AM5 (7600 + B850 + DDR5) com AM4 (5700X3D + B550 + DDR4). Os vídeos não cobriram placas B550.
- [ ] Fonte e gabinete: ainda sem vídeos.
- [ ] Vídeo 03 sem transcrição oficial: baixar quando a legenda sair (`PGd7VKud2h0`).
